from pygrabber.dshow_graph import FilterGraph

def get_available_camaras():
    devices = FilterGraph().get_input_devices()
    available_camaras = {}

    for idx, device in enumerate(devices):
        available_camaras[idx] = device

    return available_camaras

def show_available_camaras(available_camaras):

    if len(available_camaras) < 0:
        print("Não há camaras disponiveis!")
    
    for key in available_camaras:
        print(f"{key} : {available_camaras[key]}")
    

if __name__ == '__main__':
    pass