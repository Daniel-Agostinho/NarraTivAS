from recording.multimedia import AVrecorder
import time


def main():
    avrecoder = AVrecorder("test")
    avrecoder.start()
    time.sleep(11)
    avrecoder.stop()


if __name__ == '__main__':
    main()
