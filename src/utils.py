from pygrabber.dshow_graph import FilterGraph
import pyaudio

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



if __name__ == '__main__':
    pass