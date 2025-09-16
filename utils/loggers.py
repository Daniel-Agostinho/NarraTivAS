import os
from pynput import keyboard
import datetime as dt
import numpy as np


class Logger:
    def __init__(self, output_folder, game_id=None):
        self.out_folder = output_folder
        self.print_header = True
        header = ["Time Stamp", "Game", "Player_1", "Player_2", "\n"]
        self.header = "\t".join(header)
        self.game_id = game_id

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

    def log_trigger(self, trigger):
        timestamp = dt.datetime.now().strftime('%H:%M:%S.%f')
        info = f"{timestamp}: {trigger}\n"

        out_file = os.path.join(
            self.out_folder,
            f"Log.txt"
        )

        with open(out_file, "a") as file:
            file.write(info)

    def log_mood_sync(self, triggers):
        triggers = triggers[:-1]
        timestamp = dt.datetime.now().strftime('%H:%M:%S.%f')
        triggers = (timestamp, ) + triggers + ("\n", )
        text_data = np.asarray(triggers, dtype=str)
        text_to_save = "\t".join(text_data)

        out_file = os.path.join(
            self.out_folder,
            f"Log_game{self.game_id}.txt"
        )

        with open(out_file, "a") as file:
            if self.print_header:
                file.write(self.header)
                self.print_header = False

            file.write(text_to_save)

    def set_game_id(self, game_id):
        self.game_id = game_id

    def save_devices_names(self, devices, selected_devices):

        out_file = os.path.join(
            self.out_folder,
            f"Games_devices.txt",
        )

        with open(out_file, "a") as file:
            file.write(f"Game {self.game_id}: dispositivos usados {devices}\tDispositivos pedidos: {selected_devices}\n")


if __name__ == '__main__':
    pass
