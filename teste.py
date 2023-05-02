import time
import threading
from recording.audio import AudioRecorder


def main():
    audio_device = AudioRecorder("teste")
    audio_device.start()

    time.sleep(10)
    audio_device.stop()


if __name__ == '__main__':
    main()

