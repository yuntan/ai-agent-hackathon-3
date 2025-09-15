import pytest
from app.back_end.src.domain.youtube import get_youtube_metadata

def test_get_youtube_metadata():
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    metadata = get_youtube_metadata(url)
    assert metadata is not None
    assert metadata['title'] == "Rick Astley - Never Gonna Give You Up (Official Music Video)"
