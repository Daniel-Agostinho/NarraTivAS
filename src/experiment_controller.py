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
from .utils import *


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
        self.number_of_channels =None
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
        self.session_folder = os.path.abspath(os.path.join(self.out_data_path, self.session_id))
        self.logger = Logger(self.session_folder)

        # Configurar Bitalinos
        print("\n*****Configuração dos dispositivos*****\n")

        # Escolher frequencia de aquisição
        self.sampling_rate = set_sampling_rate()

        # Escolher quais biosinais adquirir
        self.acq_channels = set_acq_channels()
        self.number_of_signals = len(self.acq_channels)

        # Definir o numero de bitalinos a usar
        self.devices = set_bitalino_devices(self.acq_channels, self.sampling_rate, self.session_folder)
        
        # Escolher camara
        self.video_idx = set_video_device()

        # Escolher microfone
        self.audio_device_idx, self.audio_sampling_rate, self.number_of_channels = set_audio_device()

        if self.audio_device_idx is None or self.video_idx is None or self.devices is None:
            self.is_run = False
            print('Este sistema não possui as condições para realizar esta actividade!')

    def check_device_signals(self):
        print("\nVerificação dos sinais:")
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
                            [device.stop_signal_check() for device in self.devices]
                            figure.stop()
                            break

                    except AttributeError:
                        print("Invalid command")

    def baseline(self):
        print("\nBaseline")
        # Starting all data acquisitions
        self.avrecorder = AVrecorder(self.session_folder, video_device_idx=self.video_idx, 
                                     audio_device_idx=self.audio_device_idx, audio_sampling_rate=self.audio_sampling_rate, audio_channels=self.number_of_channels)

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

        self.muxing_video_with_audio()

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
    
    def muxing_video_with_audio(self):
        recording_data_info = self.avrecorder.recorded_data_info
        recording_folder = self.avrecorder.session_folder
        temp_folder = self.avrecorder.out_folder

        recorded_fps = recording_data_info['recorded_fps']
        camera_fps = recording_data_info['camera_fps']
        video_file = recording_data_info['video_file_name']
        audio_file = recording_data_info['audio_file_name']

        if abs(recorded_fps - camera_fps) >= 0.01:

            print("Re-encoding")
            cmd = f"ffmpeg -i {video_file} -r {str(recorded_fps)} " \
                  f"-c:v libx264 -crf 10 -preset slow -c:a copy {os.path.join(temp_folder, 'temp_video2.avi')}"
            os.system(cmd)

            print("Muxing")
            cmd = f"ffmpeg -y -ac 2 -channel_layout stereo -i {audio_file} " \
                  f"-i {os.path.join(temp_folder, 'temp_video2.avi')} -c:v libx264 -crf 10 -preset slow " \
                  f"{os.path.join(recording_folder, 'session_recoder.avi')}"
            os.system(cmd)

        else:
            print("Normal recording\nMuxing")
            cmd = f"ffmpeg -y -ac 2 -channel_layout stereo -i {audio_file} " \
                  f"-i {video_file} -c:v libx264 -crf 10 -preset slow " \
                  f"{os.path.join(recording_folder, 'session_recoder.avi')}"
            os.system(cmd)
            print("..")
        pass


if __name__ == '__main__':
    pass
