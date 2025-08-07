from moviepy.video.io.VideoFileClip import VideoFileClip

def extract_audio(video_path: str, audio_path: str) -> str:
    """
    Extracts audio from a video and saves it to the specified path.

    Args:
        video_path (str): Path to the input video file.
        audio_path (str): Path to save the output audio file.

    Returns:
        str: Path to the extracted audio file.
    """
    clip = VideoFileClip(video_path)
    clip.audio.write_audiofile(audio_path)
    print("✅ Audio extracted:", audio_path)
    return audio_path
