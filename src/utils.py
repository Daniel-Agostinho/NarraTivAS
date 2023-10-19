from pygrabber.dshow_graph import FilterGraph
import pyaudio

from signals.data_recording import RecordingDevice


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
            all_devices[device_info.get('index')] = (device_info.get('name'), int(device_info.get('defaultSampleRate')))

    return all_devices


def show_available_mics(available_mics):

    if len(available_mics) <= 0:
        print("Não há microfones disponiveis!")

    else:
        for idx, key in enumerate(available_mics):
            print(f"{idx}: {available_mics[key][0]}")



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