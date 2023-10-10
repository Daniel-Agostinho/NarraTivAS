# Built in imports
import datetime as dt
import os
import time
import json
import threading

# Third party imports
import matplotlib.pyplot as plt
from pynput import keyboard
import pyaudio

# My imports
from signals.data_recording import RecordingDevice
from plots.my_plots import Figure2
from recording.multimedia import AVrecorder
from utils.loggers import Logger
from .utils import get_available_camaras, show_available_camaras, get_available_microphones, show_available_mics


class Controller:
    def __init__(self):

        self.out_data_path = os.path.join(
            "data",
            dt.date.today().strftime("%d_%m_%Y"),
        )

        # Variaveis da sessão
        self.session_id = None
        self.session_folder = None
        self.logger = None

        # Variaveis Bitalinos
        self.acq_channels = None
        self.number_of_signals = None
        self.sampling_rate = None
        self.devices = []
        
        # Variaveis multimedia
        self.audio_device_idx = None
        self.audio_sampling_rate = None
        self.video_idx = None
        self.avrecorder = None

        # Iniciar
        self.initialization()
        self.save_session_parameters()
        self.is_run = True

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

        print("Nova sessão\n")
        self.session_id = input("ID da Sessão: ")
        self.session_folder = os.path.join(self.out_data_path, self.session_id)
        self.logger = Logger(self.session_folder)

        # Configurar Bitalinos
        print("\n*****Configuração dos dispositivos*****\n")

        # Escolher frequencia de aquisição
        self.sampling_rate = self.set_sampling_rate()

        # Escolher quais biosinais adquirir
        self.acq_channels = self.set_acq_channels()
        self.number_of_signals = len(self.acq_channels)

        # Definir o numero de bitalinos a usar
        self.devices = self.set_bitalino_devices(self.acq_channels, self.sampling_rate, self.session_folder)
        
        # Escolher camara
        self.video_idx = self.set_video_device()

        # Escolher microfone
        self.audio_device_idx, self.audio_sampling_rate = self.set_audio_device()

        if self.audio_device_idx is None or self.video_idx is None:
            self.is_run = False
            print('Este sistema não possui as condições para realizar esta actividade!')

    def check_device_signals(self):
        print("\nVerificação dos sinais:")
        plt.ion()
        figure = Figure2(self.devices, self.number_of_signals)

        self.start_devices_for_session(session=False)

        while True:
            figure.update()

            with keyboard.Events() as events:
                event = events.get(1)
                if isinstance(event, keyboard.Events.Press):
                    try:
                        event_name = event.key.char
                        if event_name == "1":
                            [device.stop() for device in self.devices]
                            figure.stop()
                            break

                    except AttributeError:
                        print("Invalid command")

    def baseline(self):
        print("\nBaseline")
        # Starting all data acquisitions
        self.avrecorder = AVrecorder(self.session_folder, video_device_idx=self.video_idx, 
                                     audio_device_idx=self.audio_device_idx, audio_sampling_rate=self.audio_sampling_rate)

        self.logger.log_trigger(0)
        self.avrecorder.start()
        self.start_devices_for_session()


        print("\nEsperando pelo menos 3 segundos")

        for eta in range(3, 0, -1):
            print(f"Vai começar em {eta} segundos")
            time.sleep(1)

        print("Carregue em 1 para começar a sessão.")

        while True:
            with keyboard.Events() as events:
                event = events.get(1)
                if isinstance(event, keyboard.Events.Press):
                    try:
                        event_name = event.key.char
                        if event_name == "1":
                            self.logger.log_trigger(1)
                            self.avrecorder.video_recorder.trigger = 1
                            [device.set_trigger(1) for device in self.devices]
                            break

                    except AttributeError:
                        print("Invalid command")

        print("Fim Baseline")

    def session_recording(self):
        print("\nInicio da Sessão")
        print("Carregue em 2 para terminar a sessão.")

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
        #self.avrecorder.clean_up()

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
    def start_devices_for_session(self, session=True):
        def start_all_devices():
            for device in self.devices:
                if session:
                    device.start()
                else:
                    device.start_signal_check()

        start_thread = threading.Thread(target=start_all_devices)
        start_thread.start()
    
    @staticmethod
    def set_audio_device():
        all_mics = get_available_microphones()

        if len(all_mics) <= 0:
            return None, None

        mapping_idx = {i: mic_key for i, mic_key in enumerate(list(all_mics.keys()))}
        possible_mics = list(mapping_idx.keys())

        print("\nConfigurar dispositivo para adquirir audio:")
        show_available_mics(all_mics)
        device_idx = input("Selecione a camara que pretende: ")

        while not isinstance(device_idx, int):
            try:
                device_idx = int(device_idx)
                if device_idx not in possible_mics:
                    print(f"Dispositivo inváilido, selecione um dos seguintes dispositivos:\n")
                    show_available_mics(all_mics)
                    device_idx = input("Selecione a camara que pretende: ")


            except ValueError:
                print(f"Dispositivo inváilido, selecione um dos seguintes dispositivos:\n")
                show_available_mics(all_mics)
                device_idx = input("Selecione a camara que pretende: ")

        device_idx = mapping_idx[device_idx]
        device_sampling_rate = all_mics[device_idx][1]

        return device_idx, device_sampling_rate

    @staticmethod
    def set_sampling_rate():
        sampling_rates = {10, 100, 1000}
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

        return sample_rate

    @staticmethod
    def set_acq_channels():
        acq_channels_options = {1, 2, 3}

        acq_channels_map = {
            1: [2],
            2: [2, 5],
            3: [0, 1, 2, 5],
        }

        print("\n1: EDA\n2: EDA + PPG\n3: Resp + ECG + EDA + PPG")
        acq_channels = input("Selecione os biosinais que pretende adquirir: ")

        while not isinstance(acq_channels, int):
            try:
                acq_channels = int(acq_channels)
                if acq_channels not in acq_channels_options:
                    print("\nSelecione uma das combinações disponiveis!")
                    print("\n1: EDA\n2: EDA + PPG\n3: Resp + ECG + EDA + PPG")
                    acq_channels = input("Selecione os biosinais que pretende adquirir: ")

            except ValueError:
                print("\nSelecione uma das combinações disponiveis!")
                print("\n1: EDA\n2: EDA + PPG\n3: Resp + ECG + EDA + PPG")
                acq_channels = input("Selecione os biosinais que pretende adquirir: ")

        return acq_channels_map[acq_channels]

    @staticmethod
    def set_bitalino_devices(acq_channels, sampling_rate, session_folder):
        number_of_devices = str(input("\nIntroduza o número de dispositivos: "))

        while not isinstance(number_of_devices, int):
            try:
                number_of_devices = int(number_of_devices)

            except ValueError:
                print("O numero de dispositivos deve ser um numero inteiro (1, 2, 3, ...)")
                number_of_devices = str(input("Introduza o número de dispositivos: "))

        current_device_id = 1
        devices = []
        while len(devices) != number_of_devices:
            print(f"\nConfigurar dispositivo {current_device_id}")
            device_id = input(f"Introduza o id do {current_device_id} device: ")
            device_name = input(f"Introduza o nome do dispositivo: ")

            try:
                new_device = RecordingDevice(device_name, device_id, acq_channels, sampling_rate, session_folder)

                devices.append(new_device)
                current_device_id += 1

            except Exception:
                print("\nNão foi possivel estabelecer esta ligação!\nTente outra vez.")

        return devices

    @staticmethod
    def set_video_device():
        available_camaras = get_available_camaras()

        if len(available_camaras) <= 0:
            return None
        
        possible_camaras = list(available_camaras.keys())
        print("\nConfigurar dispositivo para adquirir video:")
        show_available_camaras(available_camaras)
        device_idx = input("Selecione a camara que pretende: ")

        while not isinstance(device_idx, int):
            try:
                device_idx = int(device_idx)
                if device_idx not in possible_camaras:
                    print(f"Dispositivo inváilido, selecione um dos seguintes dispositivos:\n")
                    show_available_camaras(available_camaras)
                    device_idx = input("Selecione a camara que pretende: ")


            except ValueError:
                print(f"Dispositivo inváilido, selecione um dos seguintes dispositivos:\n")
                show_available_camaras(available_camaras)
                device_idx = input("Selecione a camara que pretende: ")

        return device_idx


if __name__ == '__main__':
    pass
