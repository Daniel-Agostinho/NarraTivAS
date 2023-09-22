from signals.data_recording import RecordingDevice
from plots.my_plots import Figure2
import time
import matplotlib.pyplot as plt
from recording.multimedia import VideoRecorder, AVrecorder


def main():
    video = AVrecorder('kk')
    print(f"FPS: {video.fps}; video_size {video.size}")

    time.sleep(10)
    video.start()
    time.sleep(30)
    video.stop()

    # plt.ion()
    # device1 = RecordingDevice("G", "84:BA:20:AE:BD:37", [0, 1, 2, 5], 100, "kk")
    # device2 = RecordingDevice("B", "00:21:06:BE:27:14", [0, 1, 2, 5], 100, "kk")
    # print("Ligado")
    # fig = Figure2([device1, device2], 4)
    # device1.start()
    # device2.start()
    # print("Começou")
    # time_s = time.time()
    # while True:
    #     fig.update()
    #     if time.time() - time_s > 30e10:
    #         break
    # device1.stop()
    # device2.stop()


if __name__ == '__main__':
    main()
