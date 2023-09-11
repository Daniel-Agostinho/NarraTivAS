from signals.data_recording import RecordingDevice
from plots.my_plots import Figures
import time
import matplotlib.pyplot as plt



def main():
    plt.ion()
    device = RecordingDevice("teste", "84:BA:20:AE:BD:37", [0, 1, 2, 5], 100, "kk")
    fig = Figures(device)
    device.start()

    time_s = time.time()
    while True:
        fig.update()
        if time.time() - time_s > 15:
            break
    device.stop()


if __name__ == '__main__':
    main()
