import os
import datetime as dt


def correct_logs(output_file):
    fpath = os.path.join(
        output_file,
        "Log.txt"
    )

    with open(fpath) as file:
        lines = file.readlines()

    time_stamps = []
    triggers = []
    for line in lines:
        info = line.split(": ")
        time_stamps.append(info[0])
        triggers.append(info[1].replace("\n", ""))

    new_time = [dt.datetime.strptime(time_stamp, "%H:%M:%S.%f") for time_stamp in time_stamps]
    times = [round((i - new_time[0]).total_seconds()) for i in new_time]

    new_fpath = os.path.join(
        output_file,
        "Log_sec.txt"
    )

    with open(new_fpath, "a") as file:
        for s_time, trigger in zip(times, triggers):
            file.write(f"{s_time}: {trigger}\n")


if __name__ == '__main__':
    pass
