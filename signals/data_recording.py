import copy
import os
import time
import csv


import numpy as np
import threading
from bitalino import BITalino
import datetime as dt

from .utils import get_data_one_signal, get_data_two_signals, get_data_four_signals


class RecordingDevice:
    def __init__(self, name, address, acqChannel, samplingRate, output_folder):

        self.name = name
        self.address = address
        self.acqChannel = acqChannel
        self.samplingRate = samplingRate
        self.device = BITalino(address, timeout=5)
        self.sample = 1
        self.signal_data, self.get_data, self.data_header = self.select_channels(acqChannel, samplingRate)
        self.output_folder = output_folder

        # State Variables
        self.in_session = False
        self.recording = False
        self.connected = True

        self.signal_thread = None
        self.reconnect_thread = None

        if not os.path.isdir(output_folder):
            os.makedirs(output_folder)

    def record(self, session=True):
        while self.recording:
            try:
                timestamp = dt.datetime.now().strftime('%H:%M:%S.%f')
                r = np.array(self.device.read(self.samplingRate))

                if session:
                    data_to_save = self.get_data(r, self.signal_data, session, self.samplingRate, timestamp, self.sample)
                    self.save_data(data_to_save)

                else:
                    self.signal_data = self.get_data(r, self.signal_data, session, self.samplingRate, timestamp, self.sample)

                self.sample += self.samplingRate

            except:
                self.device.stop()
                self.device.close()
                self.connected = False
                self.recording = False
                print(f'Ligação perdida com dispositivo {self.name}')

        self.signal_data = None

        if self.in_session:
            self.reconnect_thread = threading.Thread(target=self.reconnect_device)
            self.reconnect_thread.start()
            return

    def start(self, session=True):

        if self.signal_thread is not None:
            self.signal_thread.join(5)

        self.recording = True
        self.in_session = True
        self.device.start(self.samplingRate, self.acqChannel)
        self.signal_thread = threading.Thread(target=self.record, kwargs={'session': session})
        self.signal_thread.start()

    def stop(self):
        if self.connected:
            self.recording = False
            self.in_session = False
            self.signal_thread.join(5)
            self.device.stop()

        if self.reconnect_thread is not None:
            self.reconnect_thread.join(5)
            self.recording = False
            self.in_session = False

        self.sample = 1

    def close(self):
        if self.connected:
            self.device.close()
            self.connected = False

    def save_data(self, data):

        out_file = os.path.join(
            self.output_folder,
            f"{self.name}.csv"
        )

        file_exist = os.path.isfile(out_file)

        with open(out_file, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exist:
                writer.writerow(self.data_header)

            writer.writerows(data)

    def reconnect_device(self):
        n_tries = 0
        reconnected = False

        while not reconnected:
            try:
                print(f"Reconectar o dispositivo {self.name}\n")
                self.device = BITalino(self.address, timeout=5)
                reconnected = True
                self.connected = True
                print(f"Sucesso reconectou com {self.name}\n")

                if self.in_session:
                    self.start()
                    return

            except Exception:
                print(f"Falhou!\nNova tentativa dentro de 2 segundos.\n")
                time.sleep(2)
                n_tries += 1

                if not self.in_session:
                    return

    @staticmethod
    def select_channels(acq_channel, sampling_rate):
        if len(acq_channel) == 4:
            signal_data = {
                "Resp": np.zeros((sampling_rate * 8)),
                "ECG": np.zeros((sampling_rate * 8)),
                "EDA": np.zeros((sampling_rate * 8)),
                "PPG": np.zeros((sampling_rate * 8)),
            }
            data_header = ["Sample", "Time", "EDA", "PPG", "ECG", "Resp"]

            return signal_data, get_data_four_signals, data_header

        elif len(acq_channel) == 2:
            signal_data = {
                "EDA": np.zeros((sampling_rate * 8)),
                "PPG": np.zeros((sampling_rate * 8)),
            }
            data_header = ["Sample", "Time", "EDA", "PPG"]

            return signal_data, get_data_two_signals, data_header

        else:
            signal_data = {
                "EDA": np.zeros((sampling_rate * 8)),
            }
            data_header = ["Sample", "Time", "EDA"]

            return signal_data, get_data_one_signal, data_header

    def __repr__(self):
        return f"Bitalino: {self.name}"


if __name__ == '__main__':
    pass
