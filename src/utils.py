import os
import pyaudio
import configparser
from pygrabber.dshow_graph import FilterGraph
from signals.data_recording import RecordingDevice
import time
import json


def get_available_camaras():
    devices = FilterGraph().get_input_devices()
    available_camaras = {}

    for idx, device in enumerate(devices):
        available_camaras[idx] = device

    return available_camaras


def show_available_camaras(available_camaras):

    if len(available_camaras) <= 0:
        print("Não há camaras disponiveis!")
    
    else:
        for key in available_camaras:
            print(f"{key} : {available_camaras[key]}")


def get_available_microphones():
    # Create an instance of PyAudio
    p = pyaudio.PyAudio()

    # Get the number of audio I/O devices
    num_devices = p.get_device_count()
    all_devices = {}

    for i in range(num_devices):
        device_info = p.get_device_info_by_index(i)
        device_is_mic = device_info.get('maxInputChannels') > 0 and device_info.get('hostApi') == 0
        if device_is_mic:
            all_devices[device_info.get('index')] = (device_info.get('name'), int(device_info.get('defaultSampleRate')), int(device_info.get('maxInputChannels')))

    return all_devices


def show_available_mics(available_mics):

    if len(available_mics) <= 0:
        print("Não há microfones disponiveis!")

    else:
        for idx, key in enumerate(available_mics):
            print(f"{idx}: {available_mics[key][0]}")


def set_bitalino_devices(acq_channels, sampling_rate, session_folder):
    print("\nConectar os dispositivos!")
    config = configparser.ConfigParser()
    config.read(os.path.join('src', "bitalino_config.ini"))
    session_data = config["Session"]

    if len(session_data) <= 0:
        return None

    devices = []
    current_devices = {}

    for key in session_data:
        flag = True
        while flag:
            try:
                print(f"Conectar o dispositivo {key}: {session_data[key]}")
                new_device = RecordingDevice(key, session_data[key], acq_channels, sampling_rate, session_folder)
                devices.append(new_device)
                flag = False
                current_devices[key] = session_data[key]

            except Exception:
                print("\nNão foi possivel estabelecer esta ligação!\nTente outra vez.")
                print("\nVolta a tentar conecção em 5 segundos")
                time.sleep(5)

    save_session_devices_labels(current_devices, session_folder)
    return devices


def save_session_devices_labels(config, session_folder):
    file_name = os.path.join(
        session_folder,
        "devices_names.json"
    )

    with open(file_name, "w") as file:
        json.dump(config, file)


def set_audio_device():
    all_mics = get_available_microphones()

    if len(all_mics) <= 0:
        return None, None

    mapping_idx = {i: mic_key for i, mic_key in enumerate(list(all_mics.keys()))}
    possible_mics = list(mapping_idx.keys())

    print("\nConfigurar dispositivo para adquirir audio:")
    show_available_mics(all_mics)
    device_idx = input("Selecione o microfone que pretende: ")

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
    device_number_of_channels = all_mics[device_idx][2]

    return device_idx, device_sampling_rate, device_number_of_channels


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