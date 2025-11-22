from whisper_transcriber import transcribe_audio
from diarization import diarize_audio
from summarizer import generate_summaries
from formatter import format_show_notes

def process_episode(audio_path, output_path):
    print("Step 1: Transcribing audio...")
    transcript = transcribe_audio(audio_path)

    print("Step 2: Detecting speakers...")
    # FIXED: diarization expects transcript, not audio file path
    speakers = diarize_audio(transcript)

    print("Step 3: Generating summaries...")
    summary_data = generate_summaries(transcript, speakers)

    print("Step 4: Formatting show notes...")
    markdown = format_show_notes(summary_data)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(markdown)

    print("Saved:", output_path)

# Example run
if __name__ == "__main__":
    process_episode("samples/harvard_.wav", "output/episode1_notes.md")
