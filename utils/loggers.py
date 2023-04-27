import os
import threading
from pynput import keyboard
import datetime as dt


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
        return None

    def start(self):
        logger_thread = threading.Thread(target=self.logging_events)
        logger_thread.setDaemon(True)
        logger_thread.start()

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


if __name__ == '__main__':
    pass
