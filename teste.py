import time
import threading
from pynput import keyboard


class Logger:
    def __init__(self):
        self.status = True

    def record(self):
        while self.status:
            with keyboard.Events() as events:
                # Block at most one second
                event = events.get(1)
                if event is None:
                    print('You did not press a key within one second')
                else:
                    print('Received event {}'.format(event.key))
                    try:
                        trigger = event.key.char
                        if trigger == "2":
                            self.status = False
                    except:
                        print("Invalid event")


def main():
    logger = Logger()
    new_thread = threading.Thread(target=logger.record)
    new_thread.start()
    while True:
        print("Waiting")
        time.sleep(1)


if __name__ == '__main__':
    main()

