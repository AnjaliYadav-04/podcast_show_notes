import whisper
import soundfile as sf
import numpy as np

# Load Whisper model
model = whisper.load_model("base")

def transcribe_audio(path):
    # Load WAV manually (no ffmpeg needed)
    audio, sr = sf.read(path)

    # Whisper expects 16 kHz
    if sr != 16000:
        raise ValueError("ERROR: Your audio must be 16kHz WAV.\n"
                         "Convert it online or use Audacity.")

    # Convert stereo → mono if needed
    if len(audio.shape) > 1:
        audio = audio.mean(axis=1)

    # Convert to float32 for Whisper
    audio = audio.astype(np.float32)

    # Transcribe
    result = model.transcribe(audio)
    return result["text"]
