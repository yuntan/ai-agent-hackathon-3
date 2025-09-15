import pytest
from app.back_end.src.domain.transcript import get_transcript

def test_get_transcript():
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    transcript = get_transcript(url)
    assert transcript is not None
    assert isinstance(transcript, str)
    assert len(transcript) > 0
