import time
import threading
from recording.audio import AudioRecorder
from recording.video import VideoRecorder


def main():
    audio_device = AudioRecorder("teste")
    video_device = VideoRecorder("teste")
    video_device.start()
    audio_device.start()

    time.sleep(10)
    video_device.stop_record()
    audio_device.stop_record()


if __name__ == '__main__':
    main()

