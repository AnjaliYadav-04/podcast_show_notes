def diarize_audio(transcript):
    return [
        ("Speaker 1", transcript[:len(transcript)//2]),
        ("Speaker 2", transcript[len(transcript)//2:])
    ]