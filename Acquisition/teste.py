import os
import configparser


def main():
    config = configparser.ConfigParser()
    config.read(os.path.join("src", "bitalino_config.ini"))
    session_data = config["Session"]
    for key in session_data:
        print(session_data[key])


if __name__ == '__main__':
    main()
