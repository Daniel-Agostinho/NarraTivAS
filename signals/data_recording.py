import os
import numpy as np
import threading
from bitalino import BITalino


class RecordingDevice:
    def __init__(self, name, address, acqChannel, samplingRate, output_folder):
        self.name = name
        self.acqChannel = acqChannel
        self.samplingRate = samplingRate
        self.nSamples = samplingRate
        self.device = BITalino(address)
        self.eda = []
        self.ppg = []
        self.output_folder = output_folder
        self.recording = True
        self.signal_thread = None
        self.trigger = None

        if not os.path.isdir(output_folder):
            os.makedirs(output_folder)

    def record(self):
        while self.recording:
            r = np.array(self.device.read(self.nSamples))
            eda = self.convert_units(r[:, -2])
            self.eda.extend(eda.tolist())
            self.ppg.extend(r[:, -1].tolist())
            self.save_data(eda.tolist(), r[:, -1].tolist())

    def stop(self):
        self.recording = False
        self.signal_thread.join(5)
        self.device.stop()

    def save_data(self, eda, ppg):
        out_file = os.path.join(
            self.output_folder,
            f"{self.name}.txt"
        )

        file_exist = os.path.isfile(out_file)
        with open(out_file, "a") as file:
            if not file_exist:
                file.write(f"EDA\tPPG\tTrigger\n")

            for eda, ppg in zip(eda, ppg):
                if self.trigger is None:
                    file.write(f"{eda}\t{ppg}\t{0}\n")
                else:
                    file.write(f"{eda}\t{ppg}\t{self.trigger}\n")

        self.trigger = None

    @staticmethod
    def convert_units(data):
        eda = (data / 2**10) * 3.3 / 0.12
        return eda

    def start(self):
        self.device.start(self.samplingRate, self.acqChannel)
        self.signal_thread = threading.Thread(target=self.record)
        self.signal_thread.start()


if __name__ == '__main__':
    pass
