import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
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


class Figure2:
    def __init__(self, devices, n_signals):
        self.devices = devices
        self.fig = plt.figure(figsize=(19.20, 10.80))
        self.device_plot = gridspec.GridSpec(len(devices), 1, wspace=0.3, hspace=0.3)

        if n_signals == 4:
            self.signals_plots = [gridspec.GridSpecFromSubplotSpec(1, 4, subplot_spec=i,
                                                                   wspace=0.8, hspace=0.8) for i in self.device_plot]

            self.signal_layout = ["Resp", "ECG", "EDA", "PPG"]

            self.axs = {
                "Resp": [],
                "ECG": [],
                "EDA": [],
                "PPG": [],
            }

            self.axs_cache = {
                "Resp": [],
                "ECG": [],
                "EDA": [],
                "PPG": [],
            }

            self.lines = {
                "Resp": [],
                "ECG": [],
                "EDA": [],
                "PPG": [],
            }

        else:
            self.signals_plots = [gridspec.GridSpecFromSubplotSpec(1, 2, subplot_spec=i,
                                                                   wspace=0.1, hspace=0.1) for i in self.device_plot]
            self.signal_layout = ["EDA", "PPG"]

            self.axs = {
                "EDA": [],
                "PPG": [],
            }

            self.axs_cache = {
                "EDA": [],
                "PPG": [],
            }

            self.lines = {
                "EDA": [],
                "PPG": [],
            }

        for plot_loc, device in enumerate(self.devices):
            for i in range(n_signals):
                signal_name = self.signal_layout[i]
                new_ax = plt.Subplot(self.fig, self.signals_plots[plot_loc][i])
                line, = new_ax.plot([], color=self.get_color(signal_name))
                new_ax.set_title(f"{device.name} {signal_name}")
                new_ax.set_xlabel("Tempo (s)")
                new_ax.set_ylabel("Voltagem (mV)")

                if signal_name == "EDA":
                    new_ax.set_ylabel("micro Siemens (uS)")

                self.axs[signal_name].append(new_ax)
                self.lines[signal_name].append(line)
                self.axs_cache[signal_name].append(self.fig.canvas.copy_from_bbox(new_ax.bbox))
                self.fig.add_subplot(new_ax)

        self.fig.canvas.draw()
        plt.show(block=False)
        self.live_plot = True

    def update(self):
        if self.live_plot:
            for idx, device in enumerate(self.devices):
                device_data = device.signal_data
                sample_rate = device.samplingRate

                for signal in device_data:
                    signal_data = device_data[signal]
                    if signal == "EDA":
                        if len(signal_data) > 0:
                            x = np.arange(len(signal_data)) / sample_rate
                            data_size = len(signal_data)

                            if data_size < sample_rate * 8:
                                x = x[-data_size:]
                                y = np.asarray(signal_data[-data_size:])

                            else:
                                x = x[-sample_rate * 8:]
                                y = np.asarray(signal_data[-sample_rate * 8:])

                            self.lines[signal][idx].set_data(x, y)
                            signal_line = self.lines[signal][idx]
                            signal_ax = self.axs[signal][idx]
                            signal_ax.set_xlim(x.min(), x.max())
                            signal_ax.set_ylim(y.min() - 1, y.max() + 1)

                            self.fig.canvas.restore_region(self.axs_cache[signal][idx])
                            signal_ax.draw_artist(signal_line)
                            self.fig.canvas.blit(signal_ax.bbox)

                    else:
                        if len(signal_data) > 0:
                            x = np.arange(len(signal_data)) / sample_rate
                            data_size = len(signal_data)

                            if data_size < sample_rate * 8:
                                x = x[-data_size:]
                                y = np.asarray(signal_data[-data_size:])

                            else:
                                x = x[-sample_rate * 8:]
                                y = np.asarray(signal_data[-sample_rate * 8:])

                            self.lines[signal][idx].set_data(x, y)
                            signal_line = self.lines[signal][idx]
                            signal_ax = self.axs[signal][idx]
                            signal_ax.set_xlim(x.min(), x.max())
                            signal_ax.set_ylim(y.min() - 5, y.max() + 5)

                            self.fig.canvas.restore_region(self.axs_cache[signal][idx])
                            signal_ax.draw_artist(signal_line)
                            self.fig.canvas.blit(signal_ax.bbox)

            # self.fig.canvas.draw()
            self.fig.canvas.flush_events()

    def stop(self):
        self.live_plot = False
        plt.close(self.fig)

    @staticmethod
    def get_color(signal_name):
        colors = {
            "Resp": 'b',
            "ECG": 'r',
            "EDA": 'y',
            "PPG": 'g',
        }

        return colors[signal_name]


if __name__ == '__main__':
    pass
