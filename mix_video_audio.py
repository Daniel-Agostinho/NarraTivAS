import os
import sys
import argparse
import json


def merge_video_audio(session_data, session_name):

    session_folder = os.path.join(
        "data",
        session_data,
        session_name,
    )

    multimedia_folder = os.path.join(
        session_folder,
        "multimedia",
    )

    video_parameters_fpath = os.path.join(
        multimedia_folder,
        "Video_parameters.json",
    )

    with open(video_parameters_fpath, 'r') as file:
        video_data = json.load(file)

    recorded_fps = video_data['recorded_fps']
    camera_fps = video_data['camera_fps']
    video_file = video_data['video_file_name']
    audio_file = video_data['audio_file_name']

    if abs(recorded_fps - camera_fps) >= 0.01:

        print("Re-encoding")
        cmd = f"ffmpeg -i {video_file} -r {str(recorded_fps)} " \
              f"-c:v libx264 -crf 10 -preset slow -c:a copy {os.path.join(multimedia_folder, 'temp_video2.avi')}"
        os.system(cmd)

        print("Muxing")
        cmd = f"ffmpeg -y -ac 2 -channel_layout stereo -i {audio_file} " \
              f"-i {os.path.join(multimedia_folder, 'temp_video2.avi')} -c:v libx264 -crf 10 -preset slow " \
              f"{os.path.join(session_folder, 'session_recoder.avi')}"
        os.system(cmd)

    else:
        print("Normal recording\nMuxing")
        cmd = f"ffmpeg -y -ac 2 -channel_layout stereo -i {audio_file} " \
              f"-i {video_file} -c:v libx264 -crf 10 -preset slow " \
              f"{os.path.join(session_folder, 'session_recoder.avi')}"
        os.system(cmd)
        print("..")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Combine session Video and Audio")
    parser.add_argument("--date-path", required=True, help="Date of session")
    parser.add_argument("--session-path", required=True, help="Session name")

    args = parser.parse_args(sys.argv[1:])
    merge_video_audio(args.date_path, args.session_path)
