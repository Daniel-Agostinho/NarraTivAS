import numpy as np


def plot_one_signal(devices, fig, axs, axs_cache, lines):

    for idx, device in enumerate(devices):
        device_data = device.signal_data
        sample_rate = device.samplingRate
        sample = device.sample

        c_time = sample / sample_rate

        x = np.linspace(c_time - 8, c_time, sample_rate * 8)

        eda_data = device_data["EDA"]
        lines["EDA"][idx].set_data(x, eda_data)

        eda_line = lines["EDA"][idx]
        eda_ax = axs["EDA"][idx]
        eda_ax.set_xlim(c_time - 8, c_time)
        eda_ax.set_ylim(eda_data.min() - 5, eda_data.max() + 5)
        fig.canvas.restore_region(axs_cache["EDA"][idx])
        eda_ax.draw_artist(eda_line)
        fig.canvas.blit(eda_ax.bbox)

    return fig, axs, axs_cache, lines


def plot_two_signals(devices, fig, axs, axs_cache, lines):
    for idx, device in enumerate(devices):
        device_data = device.signal_data
        sample_rate = device.samplingRate
        sample = device.sample

        c_time = sample / sample_rate

        x = np.linspace(c_time - 8, c_time, sample_rate * 8)

        eda_data = device_data["EDA"]
        lines["EDA"][idx].set_data(x, eda_data)

        eda_line = lines["EDA"][idx]
        eda_ax = axs["EDA"][idx]
        eda_ax.set_xlim(c_time - 8, c_time)
        eda_ax.set_ylim(eda_data.min() - 5, eda_data.max() + 5)
        fig.canvas.restore_region(axs_cache["EDA"][idx])
        eda_ax.draw_artist(eda_line)
        fig.canvas.blit(eda_ax.bbox)

        ppg_data = device_data["PPG"]
        lines["PPG"][idx].set_data(x, ppg_data)

        ppg_line = lines["PPG"][idx]
        ppg_ax = axs["PPG"][idx]
        ppg_ax.set_xlim(c_time - 8, c_time)
        ppg_ax.set_ylim(ppg_data.min() - 5, ppg_data.max() + 5)
        fig.canvas.restore_region(axs_cache["PPG"][idx])
        ppg_ax.draw_artist(ppg_line)
        fig.canvas.blit(ppg_ax.bbox)

    return fig, axs, axs_cache, lines


def plot_four_signals(devices, fig, axs, axs_cache, lines):

    for idx, device in enumerate(devices):
        device_data = device.signal_data
        sample_rate = device.samplingRate
        sample = device.sample

        c_time = sample / sample_rate

        x = np.linspace(c_time - 8, c_time, sample_rate * 8)

        eda_data = device_data["EDA"]
        lines["EDA"][idx].set_data(x, eda_data)

        eda_line = lines["EDA"][idx]
        eda_ax = axs["EDA"][idx]
        eda_ax.set_xlim(c_time - 8, c_time)
        eda_ax.set_ylim(eda_data.min() - 5, eda_data.max() + 5)
        fig.canvas.restore_region(axs_cache["EDA"][idx])
        eda_ax.draw_artist(eda_line)
        fig.canvas.blit(eda_ax.bbox)

        ppg_data = device_data["PPG"]
        lines["PPG"][idx].set_data(x, ppg_data)

        ppg_line = lines["PPG"][idx]
        ppg_ax = axs["PPG"][idx]
        ppg_ax.set_xlim(c_time - 8, c_time)
        ppg_ax.set_ylim(ppg_data.min() - 5, ppg_data.max() + 5)
        fig.canvas.restore_region(axs_cache["PPG"][idx])
        ppg_ax.draw_artist(ppg_line)
        fig.canvas.blit(ppg_ax.bbox)

        ecg_data = device_data["ECG"]
        lines["ECG"][idx].set_data(x, ecg_data)

        ecg_line = lines["ECG"][idx]
        ecg_ax = axs["ECG"][idx]
        ecg_ax.set_xlim(c_time - 8, c_time)
        ecg_ax.set_ylim(ecg_data.min() - 5, ecg_data.max() + 5)
        fig.canvas.restore_region(axs_cache["ECG"][idx])
        ecg_ax.draw_artist(ecg_line)
        fig.canvas.blit(ecg_ax.bbox)

        resp_data = device_data["Resp"]
        lines["Resp"][idx].set_data(x, resp_data)

        resp_line = lines["Resp"][idx]
        resp_ax = axs["Resp"][idx]
        resp_ax.set_xlim(c_time - 8, c_time)
        resp_ax.set_ylim(resp_data.min() - 5, resp_data.max() + 5)
        fig.canvas.restore_region(axs_cache["Resp"][idx])
        resp_ax.draw_artist(resp_line)
        fig.canvas.blit(ppg_ax.bbox)

    return fig, axs, axs_cache, lines


if __name__ == '__main__':
    pass
