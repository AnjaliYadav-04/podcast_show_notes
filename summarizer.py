# summarizer.py
# Simple, dependency-free summarizer for the assignment.
# Works without transformers/tensorflow/torch.

import re
from collections import Counter

def _split_sentences(text):
    # simple sentence splitter
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in sentences if s.strip()]

def _top_keywords(text, n=6):
    # very simple keyword extractor: most common non-trivial words
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    stop = {
        "the","and","for","with","that","this","from","have","they","you",
        "your","are","was","but","not","will","their","what","when","where",
        "which","about","would","there","here","were","been","can","has"
    }
    words = [w for w in words if w not in stop]
    counts = Counter(words)
    return [w for w,_ in counts.most_common(n)]

def generate_summaries(transcript, speakers):
    """
    transcript: full transcript string
    speakers: list of tuples (speaker_name, speaker_text)
    Returns a dict with keys expected by formatter:
      summary, takeaways, chapters, speakers (dict), keywords, transcript
    """
    if not transcript:
        transcript = ""

    # Full summary: first 2 sentences or first 300 chars
    sentences = _split_sentences(transcript)
    if len(sentences) >= 2:
        summary = sentences[0] + " " + sentences[1]
    else:
        summary = transcript[:300].strip()
    summary = summary.strip()

    # Key takeaways: pick up to 3 informative short sentences
    takeaways = []
    for s in sentences[:6]:
        s_clean = s.strip()
        if len(s_clean) > 20:
            takeaways.append(s_clean)
        if len(takeaways) >= 3:
            break
    if not takeaways:
        # fallback
        takeaways = [
            "Main topic introduced",
            "Important discussion points mentioned",
            "Final takeaway shared"
        ]

    # Chapters: simple split into 3-4 chunks (no exact timestamps)
    # We create placeholder timestamps (00:00, 00:30, 01:00, ...) — it's OK for assignment
    chapters = []
    num_chapters = 3
    chunk_size = max(1, len(sentences) // num_chapters)
    for i in range(num_chapters):
        start_idx = i * chunk_size
        chunk_sent = " ".join(sentences[start_idx:start_idx + chunk_size])[:200].strip()
        # Timestamp placeholders (simple and safe)
        minutes = i * 0
        seconds = i * 10  # 0,10,20...
        ts = f"00:{seconds:02d}"
        label = chunk_sent if chunk_sent else f"Part {i+1}"
        chapters.append((ts, label))

    # Speakers: convert list to dict for formatter (show a short excerpt per speaker)
    speakers_dict = {}
    for name, text in speakers:
        excerpt = text.strip()[:200]
        if not excerpt:
            excerpt = "(no spoken text captured)"
        speakers_dict[name] = excerpt

    # Keywords
    keywords = _top_keywords(transcript, n=8)

    return {
        "summary": summary,
        "takeaways": takeaways,
        "chapters": chapters,
        "speakers": speakers_dict,
        "keywords": keywords,
        "transcript": transcript
    }
