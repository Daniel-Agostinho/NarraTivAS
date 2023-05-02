# Imports
import datetime as dt
import os
import threading
import time

# Third party imports
import matplotlib.pyplot as plt
from pynput import keyboard

# My imports
from signals.data_recording import RecordingDevice
from plots.my_plots import Figures
from utils.loggers import Logger
from utils.utils import correct_logs
from recording.video import VideoRecorder
from recording.audio import AudioRecorder


'''
Script for recording EDA and PPG signals using one or more Bitalino devices

The data will be stored at the data folder under the following layout:
"data/data_of_the_acquisition/session_id" 

To use:
Ex: "python data_acquisition" will initiate a new session for data acquisition for the narrativa project.
Afterwards follow the instructions to setup the devices and start the data acquisition

Created by Daniel Agostinho (danielagostinho1@gmail.com)
'''

'''
"98:D3:B1:FD:3D:FB"
"98:D3:B1:FD:3E:ED"
"84:BA:20:AE:BD:37"
'''


# Setup global variables
ACQ_CHANNELS = [2, 5]  # record A3 and A6
plt.ion()

OUTPUT_PATH = os.path.join(
    "data",
    dt.date.today().strftime("%d_%m_%Y")
)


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

        new_device = RecordingDevice(device_name, device_id, ACQ_CHANNELS, sample_rate, out_folder)
        new_fig = Figures(new_device)
        all_devices.append(new_device)
        figures.append(new_fig)

    video_recorder = VideoRecorder(OUTPUT_PATH)
    audio_recorder = AudioRecorder(OUTPUT_PATH)
    logger.start()

    print("\nPress 1 to start ....\n")

    while True:
        with keyboard.Events() as events:
            event = events.get(1)
            if isinstance(event, keyboard.Events.Press):
                try:
                    event_name = event.key.char
                    if event_name == "1":
                        for device in all_devices:
                            device.start()

                        video_recorder.start()
                        audio_recorder.start()
                        break

                except AttributeError:
                    print("Invalid command")

    while logger.status:
        for fig in figures:
            fig.update()

    # Stops acquisition
    for fig in figures:
        fig.device.stop()
        fig.close()

    video_recorder.stop_record()
    audio_recorder.stop_record()

    correct_logs(out_folder)


if __name__ == '__main__':
    main()

