from signals.data_recording import RecordingDevice
import time


def main():
    device = RecordingDevice("teste", "84:BA:20:AE:BD:37", [0, 1, 2, 5], 100, "kk")
    device.start()
    time.sleep(10)
    device.stop()


if __name__ == '__main__':
    main()
