import os
import threading
from pynput import keyboard
import datetime as dt


class Logger:
    def __init__(self, output_folder):
        self.out_folder = output_folder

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


if __name__ == '__main__':
    pass
