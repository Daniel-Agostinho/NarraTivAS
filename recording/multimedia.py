import os.path
import time
import cv2
import threading
import pyaudio
import wave
import subprocess
import json


class VideoRecorder:
    def __init__(self, output_folder, video_device=0):
        self.recording = False
        self.device_idx = video_device
        self.fps = 30
        self.fourcc = cv2.VideoWriter_fourcc(*'MJPG')   # cv2.VideoWriter_fourcc('m', 'p', '4', 'v')

        self.file_name = os.path.join(
            output_folder,
            f"session_video.avi",
        )

        self.video_capture = cv2.VideoCapture(self.device_idx)
        width = int(self.video_capture.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.video_capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.size = f"{width}x{height}"
        self.frame_size = (width, height)
        self.writer = cv2.VideoWriter(self.file_name, self.fourcc, self.fps, self.frame_size)
        self.starting_time = time.time()
        self.number_of_frames = 1
        self.video_thread = None

        self.trigger = None
        self.trigger_cooldown = self.fps * 3

    def record(self):
        while self.recording:
            ret, frame = self.video_capture.read()
            if self.trigger is not None:
                cv2.putText(frame, str(self.trigger), (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 50, 50), 4)
                if self.trigger_cooldown > 0:
                    self.trigger_cooldown -= 1
                else:
                    self.trigger = None
                    self.trigger_cooldown = self.fps * 2

            self.writer.write(frame)
            self.number_of_frames += 1
            # time.sleep(1/self.fps)

    def stop(self):
        self.recording = False
        self.video_capture.release()
        self.writer.release()
        cv2.destroyAllWindows()
        self.video_thread.join(5)

    def start(self):
        self.recording = True
        self.video_thread = threading.Thread(target=self.record)
        self.video_thread.start()


class AudioRecorder:
    def __init__(self, output_folder, rate=44100, fpb=1024, channels=2, device_idx=0):
        self.recording = False
        self.rate = rate
        self.frames_per_buffer = fpb
        self.channels = channels
        self.format = pyaudio.paInt16

        self.file_name = os.path.join(
            output_folder,
            f"session_audio.wav",
        )

        self.audio = pyaudio.PyAudio()
        self.stream = self.audio.open(format=self.format,
                                      channels=self.channels,
                                      rate=self.rate,
                                      input=True,
                                      frames_per_buffer=self.frames_per_buffer,
                                      input_device_index=device_idx)
        self.audio_frames = []
        self.audio_thread = None

    def record(self):
        self.recording = True
        self.stream.start_stream()
        while self.recording:
            data = self.stream.read(self.frames_per_buffer)
            self.audio_frames.append(data)
            if not self.recording:
                break

    def stop(self):
        if self.recording:
            self.recording = False
            self.stream.stop_stream()
            self.stream.close()
            self.audio.terminate()
            waveFile = wave.open(self.file_name, 'wb')
            waveFile.setnchannels(self.channels)
            waveFile.setsampwidth(self.audio.get_sample_size(self.format))
            waveFile.setframerate(self.rate)
            waveFile.writeframes(b''.join(self.audio_frames))
            waveFile.close()
            self.audio_thread.join(5)

    def start(self):
        self.audio_thread = threading.Thread(target=self.record)
        self.audio_thread.start()


class AVrecorder:
    def __init__(self, out_folder, audio_device_idx=0, video_device_idx=0, audio_sampling_rate=44100):
        self.out_folder = out_folder
        self.video_recorder = None
        self.audio_recorder = None
        self.video_device = video_device_idx
        self.audio_device = audio_device_idx
        self.audio_sampling_rate = audio_sampling_rate

    def start(self):
        self.video_recorder = VideoRecorder(self.out_folder, video_device=self.video_device)
        self.audio_recorder = AudioRecorder(self.out_folder, rate=self.audio_sampling_rate, device_idx=self.audio_device)

        self.audio_recorder.start()
        self.video_recorder.start()

    def stop(self):
        self.audio_recorder.stop()
        number_of_video_frames = self.video_recorder.number_of_frames
        elapsed_time = time.time() - self.video_recorder.starting_time
        recorded_fps = number_of_video_frames / elapsed_time

        self.video_recorder.stop()
        self.save_video_parameters(number_of_video_frames, elapsed_time, recorded_fps, self.video_recorder.fps)

        if abs(recorded_fps - self.video_recorder.fps) >= 0.01:
            print("Re-encoding")
            cmd = f"ffmpeg -r {str(recorded_fps)} -i {self.video_recorder.file_name} " \
                  f"-r {self.video_recorder.fps} " \
                  f"-vf scale={self.video_recorder.size} {os.path.join(self.out_folder, 'temp_video2.avi')}"
            subprocess.call(cmd, shell=True)

            print("Muxing")
            cmd = f"ffmpeg -y -ac 2 -channel_layout stereo -i {self.audio_recorder.file_name} " \
                  f"-i {os.path.join(self.out_folder, 'temp_video2.avi')} " \
                  f"-vf scale={self.video_recorder.size} {os.path.join(self.out_folder, 'session_recoder.avi')}"
            subprocess.call(cmd, shell=True)

        else:
            print("Normal recording\nMuxing")
            cmd = f"ffmpeg -y -ac 2 -channel_layout stereo -i {self.audio_recorder.file_name} " \
                  f"-i {self.video_recorder.file_name} -vf scale={self.video_recorder.size}" \
                  f"{os.path.join(self.out_folder, 'session_recoder.avi')}"
            subprocess.call(cmd, shell=True)
            print("..")

    def clean_up(self):
        if os.path.isfile(os.path.join(self.out_folder, 'temp_video2.avi')):
            os.remove(os.path.join(self.out_folder, 'temp_video2.avi'))

        os.remove(self.video_recorder.file_name)
        os.remove(self.audio_recorder.file_name)

    def save_video_parameters(self, number_of_video_frames, elapsed_time, recorded_fps, camera_fps):
        out_data = {
            'Number_of_frames': number_of_video_frames,
            'Elapsed_time': elapsed_time,
            'Recorded_fps': recorded_fps,
            'Camera_fps_setup': camera_fps,
        }

        out_file_name = os.path.join(
            self.out_folder,
            "Video_parameters.json"
        )

        with open(out_file_name, "w") as file:
            json.dump(out_data, file)


if __name__ == '__main__':
    pass
