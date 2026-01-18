from pytubefix import YouTube
import subprocess
import os
from openai import OpenAI

client = OpenAI()

def dowload_video(url, output_path="data/videos"):
    yt = YouTube(url)
    stream = yt.streams.filter(progressive=True, file_extension='mp4').first()
    stream.download(output_path)
    return stream.default_filename

def extract_audio(video_path, audio_path):
    os.makedirs(os.path.dirname(audio_path), exist_ok=True)
    command = [
        "ffmpeg", "-i", video_path,
        "-vn", "-acodec", "mp3",
        audio_path
    ]
    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def transcribe_audio(audio_path):
    with open(audio_path, "rb") as audio:
        transcription = client.audio.transcriptions.create(
            file=audio,
            model="gpt-4o-transcribe"
        )
    return transcription.text

def analyze_text(text):
    prompt = f"""
    Analise a transcrição abaixo:
    1. Gere um resumo
    2. Liste os principais tópicos
    3. Identifique o tom do vídeo

    Texto:
    {text}
    """

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
