import matplotlib.pyplot as plt
import numpy as np


class Figures:
    def __init__(self, device):
        self.fig, self.axs = plt.subplots(2, 1, constrained_layout=True)
        self.device = device

        for ax in self.axs:
            ax.set_xlabel("Tempo (s)")
            ax.set_ylabel("Voltagem (mV)")

        self.axs[0].set_title(f"{device.name} EDA")
        self.axs[0].set_ylabel("micro Siemens (uS)")
        self.axs[1].set_title(f"{device.name} PPG")

    def update(self):
        if self.device.recording:
            all_data = len(self.device.eda)
            sample_rate = self.device.samplingRate

            if all_data > 0:
                x_eda = np.arange(len(self.device.eda)) / sample_rate
                x_ppg = np.arange(len(self.device.ppg)) / sample_rate
                data_size = all_data

                if data_size < sample_rate * 12:
                    x_eda = x_eda[-data_size:]
                    x_ppg = x_ppg[-data_size:]
                    y_eda = np.asarray(self.device.eda[-data_size:])
                    y_ppg = np.asarray(self.device.ppg[-data_size:])

                else:
                    x_eda = x_eda[-sample_rate * 12:]
                    x_ppg = x_ppg[-sample_rate * 12:]
                    y_eda = np.asarray(self.device.eda[-sample_rate * 12:])
                    y_ppg = np.asarray(self.device.ppg[-sample_rate * 12:])

                self.axs[0].set_xlim(x_eda.min(), x_eda.max())
                self.axs[0].set_ylim(0, y_eda.max() + 1.5)
                self.axs[1].set_xlim(x_ppg.min(), x_ppg.max())
                self.axs[1].set_ylim(y_ppg.min() - 5, y_ppg.max() + 5)

                self.axs[0].plot(x_eda, y_eda, color="y")
                self.axs[1].plot(x_ppg, y_ppg, color="g")

                self.fig.canvas.draw()
                self.fig.canvas.flush_events()

    def close(self):
        plt.close(self.fig)


if __name__ == '__main__':
    pass
