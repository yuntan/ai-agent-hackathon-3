import pytest
from unittest.mock import patch, MagicMock, mock_open
from app.back_end.src.domain.transcript import get_transcript

@patch('yt_dlp.YoutubeDL')
@patch('os.path.exists')
@patch('builtins.open', new_callable=mock_open, read_data='test transcript')
def test_get_transcript(mock_file, mock_exists, mock_youtube_dl):
    mock_exists.return_value = True
    mock_ydl_instance = MagicMock()
    mock_youtube_dl.return_value.__enter__.return_value = mock_ydl_instance

    transcript = get_transcript('http://example.com')

    assert transcript == 'test transcript'
    mock_ydl_instance.download.assert_called_with(['http://example.com'])
