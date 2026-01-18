from pipeline import (
    dowload_video,
    extract_audio,
    transcribe_audio,
    analyze_text
)
import os

def main():
    url = input("Cole a URL do vídeo do YouTube: ")

    video_filename = dowload_video(url)
    video_path = os.path.join("data/videos", video_filename)

    audio_filename = video_filename.replace(".mp4", ".mp3")
    audio_path = os.path.join("data/audios", audio_filename)

    extract_audio(video_path, audio_path)

    print("Transcrevendo áudio...")
    text = transcribe_audio(audio_path)

    print("Analisando conteúdo...")
    analysis = analyze_text(text)

    print("\n===== ANÁLISE DO VÍDEO =====\n")
    print(analysis)

if __name__ == "__main__":
    main()
