from src.experiment_controller import Controller

'''
Script for recording EDA and PPG signals using one or more Bitalino devices

The data will be stored at the data folder under the following layout:
"data/data_of_the_acquisition/session_id" 

To use:
Ex: "python data_acquisition" will initiate a new session for data acquisition for the narrativa project.
Afterwards follow the instructions to setup the devices and start the data acquisition

Created by Daniel Agostinho (danielagostinho@dei.uc.pt)
'''


def main():
    controller = Controller()
    
    if controller.is_run:
        controller.check_device_signals()
        controller.baseline()
        controller.session_recording()


if __name__ == '__main__':
    main()

