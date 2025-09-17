import pytest
from unittest.mock import patch, MagicMock
import uuid
import sys
import os

# パスを追加してdomainモジュールをインポート可能にする
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
from domain.storage import upload_html, upload_analysis_log

@patch('domain.storage.uuid.uuid4')
@patch('google.cloud.storage.Client')
@patch('os.environ.get', return_value='test-bucket')
def test_upload_html(mock_env, mock_storage_client, mock_uuid):
    # UUIDを固定値でモック
    test_uuid = 'test-uuid-1234'
    mock_uuid.return_value = test_uuid
    
    mock_blob = MagicMock()
    mock_blob.public_url = 'http://example.com/blob.html'
    mock_bucket = MagicMock()
    mock_bucket.blob.return_value = mock_blob
    mock_storage_client.return_value.bucket.return_value = mock_bucket

    url, directory = upload_html('test html')

    # 期待されるファイルパス: UUID/result
    expected_path = f"{test_uuid}/result"
    
    assert url == 'http://example.com/blob.html'
    assert directory == test_uuid
    mock_bucket.blob.assert_called_once_with(expected_path)
    mock_blob.upload_from_string.assert_called_with('test html', content_type='text/html')

@patch('domain.storage.datetime')
@patch('google.cloud.storage.Client')
@patch('os.environ.get', return_value='test-bucket')
def test_upload_analysis_log_success(mock_env, mock_storage_client, mock_datetime):
    # 現在時刻をモック
    mock_datetime.now.return_value.strftime.return_value = '20240101_120000'
    
    mock_blob = MagicMock()
    mock_bucket = MagicMock()
    mock_bucket.blob.return_value = mock_blob
    mock_storage_client.return_value.bucket.return_value = mock_bucket

    test_log_data = {"test": "data"}
    test_directory = "test-directory"
    
    result = upload_analysis_log(test_log_data, test_directory)

    expected_path = f"{test_directory}/analysis_log_20240101_120000.json"
    
    assert result == True
    mock_bucket.blob.assert_called_once_with(expected_path)
    mock_blob.upload_from_string.assert_called_once()

@patch('os.environ.get', return_value=None)
def test_upload_analysis_log_no_bucket(mock_env):
    result = upload_analysis_log({"test": "data"}, "test-directory")
    assert result == False
