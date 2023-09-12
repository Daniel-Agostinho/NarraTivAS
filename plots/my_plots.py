import matplotlib.pyplot as plt
import numpy as np


class Figures:
    def __init__(self, device):
        self.device = device

        if len(device.acqChannel) == 4:
            self.fig, self.axs = plt.subplots(2, 2, constrained_layout=True)
            self.axs = self.axs.flatten()
            self.signal_layout = {
                "Resp": 0,
                "ECG": 1,
                "EDA": 2,
                "PPG": 3,
            }

        else:
            self.fig, self.axs = plt.subplots(2, 1, constrained_layout=True)
            self.axs = self.axs.flatten()
            self.signal_layout = {
                "EDA": 0,
                "PPG": 1,
            }

        self.colors = {
            "Resp": 'b',
            "ECG": 'r',
            "EDA": 'y',
            "PPG": 'g',
        }

        self.lines = []

        for signal in self.signal_layout:
            axs_idx = self.signal_layout[signal]
            self.axs[axs_idx].set_title(f"{device.name} {signal}")
            self.axs[axs_idx].set_xlabel("Tempo (s)")
            self.axs[axs_idx].set_ylabel("Voltagem (mV)")
            line, = self.axs[axs_idx].plot([], color=self.colors[signal])
            self.lines.append(line)

            if signal == "EDA":
                self.axs[axs_idx].set_ylabel("micro Siemens (uS)")

        self.background_cache = [self.fig.canvas.copy_from_bbox(ax.bbox) for ax in self.axs]
        self.fig.canvas.draw()

        plt.show(block=False)

    def update(self):
        if self.device.recording:
            all_data = self.device.signal_data
            sample_rate = self.device.samplingRate

            for signal in all_data:
                signal_data = all_data[signal]
                if len(signal_data) > 0:
                    x = np.arange(len(signal_data)) / sample_rate
                    data_size = len(signal_data)

                    if data_size < sample_rate * 12:
                        x = x[-data_size:]
                        y = np.asarray(signal_data[-data_size:])

                    else:
                        x = x[-sample_rate * 12:]
                        y = np.asarray(signal_data[-sample_rate * 12:])

                    axis_idx = self.signal_layout[signal]
                    self.lines[axis_idx].set_data(x, y)

                    for ax in self.background_cache:
                        self.axs[axis_idx].set_xlim(x.min(), x.max())
                        self.axs[axis_idx].set_ylim(y.min() - 2, y.max() + 2)
                        self.fig.canvas.restore_region(ax)

                    for ax, line in zip(self.axs, self.lines):
                        ax.draw_artist(line)

                    for ax in self.axs:
                        self.fig.canvas.blit(ax.bbox)


                    # self.axs[axis_idx].plot(x, y, color=self.colors[signal])

            # self.fig.canvas.draw()
            self.fig.canvas.flush_events()

    def close(self):
        plt.close(self.fig)


if __name__ == '__main__':
    pass
