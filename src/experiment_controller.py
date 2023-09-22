# Built in imports
import datetime as dt
import os
import time
import json
import threading
from multiprocessing import Process

# Third party imports
import matplotlib.pyplot as plt
from pynput import keyboard

# My imports
from signals.data_recording import RecordingDevice
from plots.my_plots import Figures, Figure2
from recording.multimedia import AVrecorder
from utils.loggers import Logger


class Controller:
    def __init__(self, acq_channels=None):

        if acq_channels is None:
            acq_channels = [0, 1, 2, 5]
            self.number_of_signals = len(acq_channels)

        else:
            self.number_of_signals = len(acq_channels)

        self.out_data_path = os.path.join(
            "data",
            dt.date.today().strftime("%d_%m_%Y"),
        )

        self.session_id = None
        self.acq_channels = acq_channels
        self.sampling_rate = None
        self.devices = []
        self.session_folder = None
        self.logger = None
        self.initialization()
        self.save_session_parameters()
        self.avrecorder = None

    def initialization(self):

        welcome_phrase = ''' 
            ##############################
            #                            #
            #          Projeto           #
            #         NarraTivAS         #
            #                            #
            ##############################
            '''
        print(welcome_phrase)

        sampling_rates = {10, 100, 1000}

        print("Nova sessão\n")
        self.session_id = input("ID da Sessão: ")
        self.session_folder = os.path.join(self.out_data_path, self.session_id)
        self.logger = Logger(self.session_folder)
        print("\n*****Configuração dos dispositivos*****\n")
        sample_rate = str(input("Escolha o sample rate [10, 100, 1000]: "))

        while not isinstance(sample_rate, int):
            try:
                sample_rate = int(sample_rate)

                if sample_rate not in sampling_rates:
                    print("\nFrequencias suportadas são apenas [10, 100, 1000]")
                    sample_rate = str(input("Escolha o sample rate [10, 100, 1000]: "))

            except ValueError:
                print("\nFrequencias suportadas são apenas [10, 100, 1000]")
                sample_rate = str(input("Escolha o sample rate [10, 100, 1000]: "))

        self.sampling_rate = sample_rate
        number_of_devices = str(input("\nIntroduza o número de dispositivos: "))

        while not isinstance(number_of_devices, int):
            try:
                number_of_devices = int(number_of_devices)

            except ValueError:
                print("O numero de dispositivos deve ser um numero inteiro (1, 2, 3, ...)")
                number_of_devices = str(input("Introduza o número de dispositivos: "))

        current_device_id = 1

        while len(self.devices) != number_of_devices:
            print(f"\nConfigurar dispositivo {current_device_id}")
            device_id = input(f"Introduza o id do {current_device_id} device: ")
            device_name = input(f"Introduza o nome do dispositivo: ")

            try:
                new_device = RecordingDevice(device_name, device_id, self.acq_channels, self.sampling_rate,
                                             self.session_folder)

                self.devices.append(new_device)
                current_device_id += 1

            except Exception:
                print("\nNão foi possivel estabelecer esta ligação!\nTente outra vez.")

    def baseline(self):
        plt.ion()
        figure = Figure2(self.devices, self.number_of_signals)

        print("\n\nBaseline começa em 3 segundos")

        for eta in range(3, 0, -1):
            print(f"Vai começar em {eta} segundos")
            time.sleep(1)

        # Starting all data acquisitions
        self.avrecorder = AVrecorder(self.session_folder)
        self.logger.log_trigger(0)

        #self.avrecorder.start()
        self.start_av_recording()
        self.start_devices()
        #[device.start() for device in self.devices]

        print("Carregue em 1 para começar a sessão.")

        while True:
            figure.update()

            with keyboard.Events() as events:
                event = events.get(1)
                if isinstance(event, keyboard.Events.Press):
                    try:
                        event_name = event.key.char
                        if event_name == "1":
                            self.logger.log_trigger(1)
                            self.avrecorder.video_recorder.trigger = 1
                            [device.set_trigger(1) for device in self.devices]
                            figure.stop()
                            break

                    except AttributeError:
                        print("Invalid command")

        print("Fim Baseline")

    def session_recording(self):
        print("\nInicio da Sessão")
        recording = True

        while recording:
            with keyboard.Events() as events:
                event = events.get(1)
                if self.logger.valid_event(event):
                    trigger = event.key.char
                    print(f"Evento: {trigger}")
                    self.logger.log_trigger(trigger)
                    [device.set_trigger(trigger) for device in self.devices]

                    if trigger == "2":
                        [device.set_trigger(2) for device in self.devices]
                        [device.stop() for device in self.devices]
                        self.avrecorder.stop()
                        recording = False

        print("Fim da Sessão")
        self.avrecorder.clean_up()

    def save_session_parameters(self):
        out_file = os.path.join(
            self.session_folder,
            "session_parameters.json",
        )

        data_out = {
            "session_id": self.session_id,
            "sampling_rate": self.sampling_rate,
            "channels": self.acq_channels,
        }

        with open(out_file, "w") as file:
            json.dump(data_out, file)

    # To further test later if necessary
    def start_devices(self):
        def start_all_devices():
            for device in self.devices:
                device.start()

        process = Process(target=start_all_devices)
        process.start()
        process.join()

    def start_av_recording(self):
        process = Process(target=self.avrecorder.start)
        process.start()
        process.join()


if __name__ == '__main__':
    pass
