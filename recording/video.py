import os.path

import cv2
import threading


class VideoRecorder:
    def __init__(self, output_folder, show=False):
        self.recording = False
        self.device_idx = 0
        self.fps = 60
        self.fourcc = cv2.VideoWriter_fourcc('m', 'p', '4', 'v')
        self.frame_size = (1280, 720)
        self.file_name = os.path.join(
            output_folder,
            f"session_video.mp4",
        )
        self.video_capture = cv2.VideoCapture(self.device_idx, cv2.CAP_DSHOW)
        self.writer = cv2.VideoWriter(self.file_name, self.fourcc, self.fps, self.frame_size)
        self.show = show

    def record(self):
        while self.recording:
            ret, frame = self.video_capture.read()
            if ret:
                self.writer.write(frame)
                if self.show:
                    cv2.imshow("Video", frame)

    def stop_record(self):
        self.recording = False
        self.video_capture.release()
        self.writer.release()
        cv2.destroyAllWindows()

    def start(self):
        video_thread = threading.Thread(target=self.record)
        video_thread.setDaemon(True)
        video_thread.start()


if __name__ == '__main__':
    pass
