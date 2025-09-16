import numpy as np

channel_list = {
    1: {"EDA": -1},
    2: {"EDA": -2,
        "PPG": -1},
    4: {"Resp": -4,
        "ECG": -3,
        "EDA": -2,
        "PPG": -1},
}


def get_data_one_signal(bitalino_data, signal_data, session, n_samples, time_stamp, current_sample):
    eda_data = convert_units(bitalino_data[:, -1])

    if session:
        samples = [current_sample + sample for sample in range(n_samples)]
        times = [time_stamp for _ in range(n_samples)]

        data2save = np.vstack([samples, times, eda_data]).transpose().tolist()
        return data2save

    else:
        temp_data = np.append(signal_data["EDA"], eda_data)
        signal_data["EDA"] = temp_data[n_samples:]

        return signal_data


def get_data_two_signals(bitalino_data, signal_data, session, n_samples, time_stamp, current_sample):
    eda_data = convert_units(bitalino_data[:, -2])
    ppg_data = bitalino_data[:, -1]

    if session:
        samples = [current_sample + sample for sample in range(n_samples)]
        times = [time_stamp for _ in range(n_samples)]
        data = eda_data, ppg_data
        data2save = np.vstack([samples, times, *data]).transpose().tolist()
        return data2save

    else:
        temp_data = np.append(signal_data["EDA"], eda_data)
        signal_data["EDA"] = temp_data[n_samples:]

        temp_data = np.append(signal_data["PPG"], ppg_data)
        signal_data["PPG"] = temp_data[n_samples:]

        return signal_data


def get_data_four_signals(bitalino_data, signal_data, session, n_samples, time_stamp, current_sample):
    eda_data = convert_units(bitalino_data[:, -2])
    ppg_data = bitalino_data[:, -1]
    ecg_data = bitalino_data[:, -3]
    resp_data = bitalino_data[:, -4]

    if session:
        samples = [current_sample + sample for sample in range(n_samples)]
        times = [time_stamp for _ in range(n_samples)]
        data = eda_data, ppg_data, ecg_data, resp_data
        data2save = np.vstack([samples, times, *data]).transpose().tolist()
        return data2save

    else:
        temp_data = np.append(signal_data["EDA"], eda_data)
        signal_data["EDA"] = temp_data[n_samples:]

        temp_data = np.append(signal_data["PPG"], ppg_data)
        signal_data["PPG"] = temp_data[n_samples:]

        temp_data = np.append(signal_data["ECG"], ecg_data)
        signal_data["ECG"] = temp_data[n_samples:]

        temp_data = np.append(signal_data["Resp"], resp_data)
        signal_data["Resp"] = temp_data[n_samples:]

        return signal_data


def convert_units(data):
    eda = (data / 2**10) * 3.3 / 0.066
    return eda


if __name__ == '__main__':
    pass
