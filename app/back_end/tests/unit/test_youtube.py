import pytest
from unittest.mock import patch, MagicMock
from app.back_end.src.domain.youtube import get_youtube_metadata

@patch('yt_dlp.YoutubeDL')
def test_get_youtube_metadata(mock_youtube_dl):
    mock_info = {
        'title': 'Test Title',
        'description': 'Test Description',
        'thumbnail': 'http://example.com/thumb.jpg',
        'duration': 60,
        'channel': 'Test Channel',
    }
    mock_ydl_instance = MagicMock()
    mock_ydl_instance.extract_info.return_value = mock_info
    mock_youtube_dl.return_value.__enter__.return_value = mock_ydl_instance

    metadata = get_youtube_metadata('http://example.com')

    assert metadata['title'] == 'Test Title'
    assert mock_ydl_instance.extract_info.called
