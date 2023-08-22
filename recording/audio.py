import os.path
import threading
import pyaudio
import wave


class AudioRecorder:
    def __init__(self, output_folder, rate=44100, fpb=1024, channels=2):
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
                                      frames_per_buffer=self.frames_per_buffer)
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

    def stop_record(self):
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


if __name__ == '__main__':
    pass
