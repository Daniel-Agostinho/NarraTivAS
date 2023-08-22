import os.path
import time
import cv2
import threading


class VideoRecorder:
    def __init__(self, output_folder):
        self.recording = False
        self.device_idx = 0
        self.fps = 30
        self.fourcc = cv2.VideoWriter_fourcc(*'MJPG')   # cv2.VideoWriter_fourcc('m', 'p', '4', 'v')

        self.file_name = os.path.join(
            output_folder,
            f"session_video.avi",
        )

        self.video_capture = cv2.VideoCapture(self.device_idx)
        width = int(self.video_capture.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.video_capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.frame_size = (width, height)
        self.writer = cv2.VideoWriter(self.file_name, self.fourcc, self.fps, self.frame_size)
        self.starting_time = None
        self.number_of_frames = 1
        self.video_thread = None

    def record(self):
        self.starting_time = time.time()
        while self.recording:
            ret, frame = self.video_capture.read()
            self.writer.write(frame)
            self.number_of_frames += 1

    def stop_record(self):
        self.recording = False
        self.video_capture.release()
        self.writer.release()
        cv2.destroyAllWindows()
        self.video_thread.join(5)

    def start(self):
        self.recording = True
        self.video_thread = threading.Thread(target=self.record)
        self.video_thread.start()


if __name__ == '__main__':
    pass
