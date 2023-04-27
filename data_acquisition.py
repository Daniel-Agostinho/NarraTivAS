import datetime as dt
import time

from bitalino import BITalino
import os
import threading
import matplotlib.pyplot as plt
import numpy as np
from pynput import keyboard

'''
Script for recording EDA and PPG signals using one or more Bitalino devices

The data will be stored at the data folder under the following layout:
"data/data_of_the_acquisition/session_id" 

To use:
Ex: "python data_acquisition" will initiate a new session for data acquisition for the narrativa project.
Afterwards follow the instructions to setup the devices and start the data acquisition

Created by Daniel Agostinho (danielagostinho1@gmail.com)
'''
#"98:D3:B1:FD:3D:FB"
# "98:D3:B1:FD:3E:ED"
# "84:BA:20:AE:BD:37"

# Setup global variables
ACQ_CHANNELS = [2, 5]  # record A3 and A6
plt.ion()

OUTPUT_PATH = os.path.join(
    "data",
    dt.date.today().strftime("%d_%m_%Y")
)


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


class RecordingDevice:
    def __init__(self, name, address, acqChannel, samplingRate, output_folder, logger):
        self.name = name
        self.acqChannel = acqChannel
        self.samplingRate = samplingRate
        self.nSamples = samplingRate
        self.device = BITalino(address)
        self.eda = []
        self.ppg = []
        self.output_folder = output_folder
        self.logger = logger
        self.recording = True

        if not os.path.isdir(output_folder):
            os.makedirs(output_folder)

    def start_record(self):
        self.device.start(self.samplingRate, self.acqChannel)

    def update_record(self):
        self.start_record()
        while self.logger.status:
            r = np.array(self.device.read(self.nSamples))
            eda = self.convert_units(r[:, -2])
            self.eda.extend(eda.tolist())
            self.ppg.extend(r[:, -1].tolist())
            self.save_data(eda.tolist(), r[:, -1].tolist())

    def stop_recording(self):
        self.device.stop()

    def save_data(self, eda, ppg):
        out_file = os.path.join(
            self.output_folder,
            f"{self.name}.txt"
        )

        file_exist = os.path.isfile(out_file)
        with open(out_file, "a") as file:
            if not file_exist:
                file.write(f"EDA    PPG\n")
            for eda, ppg in zip(eda, ppg):
                file.write(f"{eda}  {ppg}\n")

    @staticmethod
    def convert_units(data):
        eda = (data / 2**10) * 3.3 / 0.12
        return eda


class Logger:
    def __init__(self, output_folder):
        self.status = True
        self.out_folder = output_folder

    def logging_events(self):
        while self.status:
            with keyboard.Events() as events:
                event = events.get(1)
                if self.valid_event(event):
                    trigger = event.key.char
                    print(f"Evento: {trigger}")
                    self.log_trigger(trigger, self.out_folder)

                    if trigger == "2":
                        self.status = False

    @staticmethod
    def valid_event(event):
        if event is None:
            return False

        if isinstance(event, keyboard.Events.Press):
            try:
                trigger = event.key.char
                if trigger is None:
                    return False
                return True
            except AttributeError:
                return False

        return False

    @staticmethod
    def log_trigger(trigger, output_file):
        timestamp = dt.datetime.now().strftime('%H:%M:%S.%f')
        info = f"{timestamp}: {trigger}\n"

        out_file = os.path.join(
            output_file,
            f"Log.txt"
        )

        with open(out_file, "a") as file:
            file.write(info)


def correct_logs(output_file):
    fpath = os.path.join(
        output_file,
        "Log.txt"
    )

    with open(fpath) as file:
        lines = file.readlines()

    time_stamps = []
    triggers = []
    for line in lines:
        info = line.split(": ")
        time_stamps.append(info[0])
        triggers.append(info[1].replace("\n", ""))

    new_time = [dt.datetime.strptime(time_stamp, "%H:%M:%S.%f") for time_stamp in time_stamps]
    times = [round((i - new_time[0]).total_seconds()) for i in new_time]

    new_fpath = os.path.join(
        output_file,
        "Log_sec.txt"
    )

    with open(new_fpath, "a") as file:
        for s_time, trigger in zip(times, triggers):
            file.write(f"{s_time}: {trigger}\n")


def main():
    initialization = ''' 
    ##############################
    #                            #
    #          Projeto           #
    #         NarraTivAS         #
    #                            #
    ##############################
    '''

    print(initialization)

    # Storing relevant data
    all_devices = []
    figures = []
    sampling_rates = {10, 100, 1000}

    print("Nova sessão\n")
    participant_id = input("ID da Sessão: ")
    out_folder = os.path.join(OUTPUT_PATH, participant_id)

    print("\n*****Configuração dos dispositivos*****\n")
    sample_rate = int(input("Escolha o sample rate [10, 100, 1000]: "))

    while sample_rate not in sampling_rates:
        print("Frequencias suportadas são apenas [10, 100, 1000]")
        sample_rate = int(input("Escolha o sample rate [10, 100, 1000]: "))
        
    number_of_devices = int(input("Introduza o número de dispositivos: "))
    logger = Logger(out_folder)

    for i in range(number_of_devices):
        print(f"\nConfigurar dispositivo {i + 1}")
        device_id = input(f"Introduza o id do {i + 1} device: ")
        device_name = input(f"Introduza o nome do dispositivo: ")

        new_device = RecordingDevice(device_name, device_id, ACQ_CHANNELS, sample_rate, out_folder, logger)
        new_fig = Figures(new_device)
        all_devices.append(new_device)
        figures.append(new_fig)

    keybord_thread = threading.Thread(target=logger.logging_events)
    keybord_thread.start()
    all_threads = []

    print("\nPress 1 to start ....\n")

    while True:
        with keyboard.Events() as events:
            event = events.get(1)
            if isinstance(event, keyboard.Events.Press):
                try:
                    event_name = event.key.char
                    if event_name == "1":
                        for device in all_devices:
                            device_thread = threading.Thread(target=device.update_record)
                            device_thread.start()
                            all_threads.append(device_thread)
                        break
                except AttributeError:
                    print("Invalid command")

    while logger.status:
        for fig in figures:
            fig.update()

    # Stops acquisition
    for fig in figures:
        fig.close()

    keybord_thread.join()
    correct_logs(out_folder)


if __name__ == '__main__':
    main()

