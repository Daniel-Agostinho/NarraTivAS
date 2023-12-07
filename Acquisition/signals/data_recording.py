import os
import numpy as np
import threading
from bitalino import BITalino
import datetime as dt


class RecordingDevice:
    def __init__(self, name, address, acqChannel, samplingRate, output_folder):
        self.name = name
        self.acqChannel = acqChannel
        self.samplingRate = samplingRate
        self.nSamples = samplingRate
        self.device = BITalino(address, timeout=10)
        self.sample = 1

        if len(acqChannel) == 4:
            self.signal_data = {
                "Resp": [],
                "ECG": [],
                "EDA": [],
                "PPG": [],
            }

            self.channel_list = {
                "Resp": -4,
                "ECG": -3,
                "EDA": -2,
                "PPG": -1,
            }

        elif len(acqChannel) == 2:
            self.signal_data = {
                "EDA": [],
                "PPG": [],
            }

            self.channel_list = {
                "EDA": -2,
                "PPG": -1,
            }
        
        else:
            self.signal_data = {
                "EDA": [],
            }

            self.channel_list = {
                "EDA": -1,
            }

        self.output_folder = output_folder
        self.recording = True
        self.signal_thread = None
        self.trigger = 0
        self.data_header = list(self.signal_data.keys())

        if not os.path.isdir(output_folder):
            os.makedirs(output_folder)

    def record(self):
        while self.recording:
            try:
                timestamp = dt.datetime.now().strftime('%H:%M:%S.%f')
                r = np.array(self.device.read(self.nSamples))
                data_to_save = []
                for signal in self.channel_list:
                    data = r[:, self.channel_list[signal]]
                    if signal == "EDA":
                        data = self.convert_units(data)
                    data_to_save.append(data.tolist())

                self.save_data(np.asarray(data_to_save).transpose(), timestamp)
                self.sample += self.nSamples

            except:
                print(f'Ligação perdida com dispositivo {self.name}')
                self.recording = False
                self.device.stop()
                self.device.close()

    def signal_check(self):
        while self.recording:
            try:
                r = np.array(self.device.read(self.nSamples))
                for signal in self.channel_list:
                    data = r[:, self.channel_list[signal]]
                    if signal == "EDA":
                        data = self.convert_units(data)
                    self.signal_data[signal].extend(data.tolist())
            except:
                print(f'Ligação perdida com dispositivo {self.name}')
                self.recording = False
                self.device.stop()

        self.signal_data = None

    def stop(self):
        if self.recording:
            self.recording = False
            self.signal_thread.join(5)
            self.device.stop()
            self.device.close()

    def stop_signal_check(self):
        if self.recording:
            self.recording = False
            self.signal_thread.join(5)
            self.device.stop()

    def save_data(self, data, time_stamp):
        out_file = os.path.join(
            self.output_folder,
            f"{self.name}.txt"
        )

        file_exist = os.path.isfile(out_file)
        with open(out_file, "a") as file:

            if not file_exist:
                header = self.data_header
                header.append("Trigger")
                header.insert(0, "Sample")
                header.insert(1, "Time")
                header = "\t".join(header)
                file.write(f"{header}\n")

            samples_id = np.arange(self.sample, self.sample + self.nSamples)
            text_data = np.asarray([(y, time_stamp, *x, self.trigger) for y, x in zip(samples_id, data)], dtype=str)
            text_to_save = "\n".join("\t".join(x) for x in text_data)
            file.write(f"{text_to_save}\n")

        self.trigger = 0

    @staticmethod
    def convert_units(data):
        eda = (data / 2**10) * 3.3 / 0.12
        return eda

    def start(self):
        self.recording = True
        self.device.start(self.samplingRate, self.acqChannel)
        self.signal_thread = threading.Thread(target=self.record)
        self.signal_thread.start()

    def set_trigger(self, trigger):
        self.trigger = trigger

    def start_signal_check(self):
        self.recording = True
        self.device.start(self.samplingRate, self.acqChannel)
        self.signal_thread = threading.Thread(target=self.signal_check)
        self.signal_thread.start()


if __name__ == '__main__':
    pass
