import sys
import os
import yt_dlp
from pydub import AudioSegment

TEMPORARY_STORAGE = "downloads"

def fetch_media_files(artist_query, video_limit):
    os.makedirs(TEMPORARY_STORAGE, exist_ok=True)

    downloader_config = {
        'format': 'bestaudio/best',
        'outtmpl': f'{TEMPORARY_STORAGE}/%(title)s.%(ext)s',
        'quiet': True
    }

    with yt_dlp.YoutubeDL(downloader_config) as fetcher:
        fetcher.download([f"ytsearch{video_limit}:{artist_query} songs"])


def process_and_slice(time_limit):
    media_list = os.listdir(TEMPORARY_STORAGE)
    processed_items = []

    for media_item in media_list:
        if media_item.endswith(('.webm', '.m4a', '.mp3')):
            full_path = os.path.join(TEMPORARY_STORAGE, media_item)
            sound_segment = AudioSegment.from_file(full_path)
            sliced_audio = sound_segment[:time_limit * 1000]

            output_filename = media_item.split('.')[0] + "_trimmed.mp3"
            sliced_audio.export(os.path.join(TEMPORARY_STORAGE, output_filename), format="mp3")
            processed_items.append(output_filename)

    return processed_items


def combine_tracks(track_list, destination_file):
    combined_result = AudioSegment.empty()

    for track in track_list:
        audio_track = AudioSegment.from_mp3(os.path.join(TEMPORARY_STORAGE, track))
        combined_result += audio_track

    combined_result.export(destination_file, format="mp3")


def execute_program():
    if len(sys.argv) != 5:
        print("Usage: python <program.py> <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>")
        sys.exit()

    artist_name = sys.argv[1]
    try:
        video_count = int(sys.argv[2])
        clip_duration = int(sys.argv[3])
    except:
        print("NumberOfVideos and AudioDuration must be integers")
        sys.exit()

    result_file = sys.argv[4]

    if video_count <= 10:
        print("NumberOfVideos must be greater than 10")
        sys.exit()

    if clip_duration <= 20:
        print("AudioDuration must be greater than 20 seconds")
        sys.exit()

    try:
        fetch_media_files(artist_name, video_count)
        processed_clips = process_and_slice(clip_duration)
        combine_tracks(processed_clips, result_file)
        print("Mashup created successfully:", result_file)
    except Exception as err:
        print("Error occurred:", str(err))


if __name__ == "__main__":
    execute_program()
