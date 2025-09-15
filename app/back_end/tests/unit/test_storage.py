import pytest
from unittest.mock import patch, MagicMock
from app.back_end.src.domain.storage import upload_html

@patch('google.cloud.storage.Client')
@patch('os.environ.get', return_value='test-bucket')
def test_upload_html(mock_env, mock_storage_client):
    mock_blob = MagicMock()
    mock_blob.public_url = 'http://example.com/blob.html'
    mock_bucket = MagicMock()
    mock_bucket.blob.return_value = mock_blob
    mock_storage_client.return_value.bucket.return_value = mock_bucket

    url = upload_html('test html')

    assert url == 'http://example.com/blob.html'
    mock_bucket.blob.assert_called_once()
    mock_blob.upload_from_string.assert_called_with('test html', content_type='text/html')
