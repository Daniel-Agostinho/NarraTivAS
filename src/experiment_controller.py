# Built in imports
import datetime as dt
import os
import time
import json

# Third party imports
from pynput import keyboard

# My imports
from plots.my_plots import Figure
from recording.multimedia import AVrecorder
from utils.loggers import Logger
from .utils import set_bitalino_devices, set_audio_device, set_video_device, RecordingDevice
from .configs import show_welcome_message


class Controller:
    def __init__(self):

        self.out_data_path = None

        # Session variables
        self.user = None
        self.session_id = None
        self.session_folder = None
        self.logger = None

        # Bitalinos variables
        self.acq_channels = None
        self.number_of_signals = None
        self.sampling_rate = None
        self.devices = []
        
        # Multimedia variables
        self.multimedia = True
        self.audio_device_idx = None
        self.audio_sampling_rate = None
        self.number_of_channels = None
        self.video_idx = None
        self.avrecorder = None

        # Initialization
        self.initialization()
        self.save_session_parameters()
        self.is_run = True

    def initialization(self):

        show_welcome_message()

        print("New session\n")
        self.session_id = input("Session ID: ")
        self.session_folder = self.get_output_folder(self.session_id)
        self.logger = Logger(self.session_folder)

        # Bitalinos configuration
        print("\n*****Devices Configuration*****\n")
        self.sampling_rate, self.acq_channels, self.devices = set_bitalino_devices(self.session_folder)
        self.number_of_signals = len(self.acq_channels)

        # Define multimedia variables
        
        if self.multimedia:
            # Chose camera
            self.video_idx = set_video_device()

            # Chose microphone
            self.audio_device_idx, self.audio_sampling_rate, self.number_of_channels = set_audio_device()

            if self.audio_device_idx is None or self.video_idx is None:
                self.is_run = False
                print('System requires multimedia setup!')

            self.avrecorder = AVrecorder(self.session_folder, video_device_idx=self.video_idx,
                                         audio_device_idx=self.audio_device_idx,
                                         audio_sampling_rate=self.audio_sampling_rate,
                                         audio_channels=self.number_of_channels)

        if self.devices is None:
            self.is_run = False
            print('System requires biosensors setup!')

    def check_device_signals(self):
        print("\nBiosignal Visualization:\n")
        figure = Figure(self.devices, self.number_of_signals)

        [device.start(session=False) for device in self.devices]
        figure.update(self.devices)
        [device.stop() for device in self.devices]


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


    @staticmethod
    def get_output_folder(session_id):
        exp_date = dt.date.today().strftime("%d_%m_%Y")
        return os.path.join("data", exp_date, session_id)

    def session_recording(self):
        print("Baseline\n")

        # Starting all data acquisitions
        self.logger.log_trigger(0)

        if self.multimedia:
            self.avrecorder.start()

        [device.start() for device in self.devices]

        print("Wait at least 3 seconds\n")

        for eta in range(3, 0, -1):
            print(f"Waiting {eta}....")
            time.sleep(1)

        print("Press one to start the session.\n")

        while True:
            with keyboard.Events() as events:
                event = events.get(1)
                if isinstance(event, keyboard.Events.Press):
                    try:
                        event_name = event.key.char
                        if event_name == "1":
                            self.logger.log_trigger(1)
                            self.avrecorder.video_recorder.trigger = 1
                            break

                    except AttributeError:
                        print("Invalid command")

        recording = True

        print("Session Started\n")

        print("Press 2 to end the Session.\n")

        while recording:
            with keyboard.Events() as events:
                event = events.get(1)
                if self.logger.valid_event(event):
                    trigger = event.key.char
                    print(f"Evento: {trigger}")
                    self.logger.log_trigger(trigger)
                    RecordingDevice.trigger_state = trigger

                    if trigger == "2":
                        self.avrecorder.video_recorder.trigger = 2
                        recording = False

        print("Waiting...")
        time.sleep(2)
        print("Close Video/Audio Recording")
        self.avrecorder.stop()
        print("Closing Biosensors Recording")
        [device.stop() for device in self.devices]
        [device.close() for device in self.devices]
        print("Session end!")


if __name__ == '__main__':
    pass
