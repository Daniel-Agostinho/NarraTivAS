import time

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from .utils import plot_one_signal, plot_four_signals, plot_two_signals


class Figure:
    def __init__(self, devices, n_signals):
        self.fig = plt.figure(figsize=(19.20, 10.80))
        self.device_plot = gridspec.GridSpec(len(devices), 1, wspace=0.3, hspace=0.3)
        self. signal_plots, self.signal_layout, self.axs, self.axs_cache, self.lines = None, None, None, None, None
        self.plot_func = None

        self.initialize(n_signals)
        self.first_draw(n_signals, devices)
        self.fig.canvas.draw()
        plt.show(block=False)
        self.live_plot = True

    def update(self, devices):
        plt.ion()
        while self.live_plot:
            self.fig, self.axs, self.axs_cache, self.lines = self.plot_func(devices, self.fig, self.axs, self.axs_cache, self.lines)
            self.fig.canvas.flush_events()

            if not plt.fignum_exists(1):
                self.live_plot = False
        plt.ioff()

    def stop(self):
        self.live_plot = False
        plt.close(self.fig)
        plt.close("all")

    @staticmethod
    def get_color(signal_name):
        colors = {
            "Resp": 'b',
            "ECG": 'r',
            "EDA": 'y',
            "PPG": 'g',
        }

        return colors[signal_name]

    def initialize(self, n_signals):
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

            self.plot_func = plot_four_signals

        elif n_signals == 2:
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

            self.plot_func = plot_two_signals

        else:
            self.signals_plots = [gridspec.GridSpecFromSubplotSpec(1, 1, subplot_spec=i,
                                                                   wspace=0.1, hspace=0.1) for i in self.device_plot]
            self.signal_layout = ["EDA"]

            self.axs = {
                "EDA": [],
            }

            self.axs_cache = {
                "EDA": [],
            }

            self.lines = {
                "EDA": [],
            }

            self.plot_func = plot_one_signal

    def first_draw(self, n_signals, devices):

        for plot_loc, device in enumerate(devices):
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


if __name__ == '__main__':
    pass
