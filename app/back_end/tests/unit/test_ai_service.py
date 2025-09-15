import pytest
from unittest.mock import patch, MagicMock
from app.back_end.src.domain.ai_service import generate_markdown, generate_html

@patch('google.generativeai.GenerativeModel')
def test_generate_markdown(mock_model):
    mock_model_instance = MagicMock()
    mock_model_instance.generate_content.return_value.text = 'test markdown'
    mock_model.return_value = mock_model_instance

    markdown = generate_markdown({'title': 't', 'description': 'd'}, 'test transcript')

    assert markdown == 'test markdown'
    mock_model_instance.generate_content.assert_called_once()

@patch('google.generativeai.GenerativeModel')
def test_generate_html(mock_model):
    mock_model_instance = MagicMock()
    mock_model_instance.generate_content.return_value.text = 'test html'
    mock_model.return_value = mock_model_instance

    html = generate_html('test markdown', 'default')

    assert html == 'test html'
    mock_model_instance.generate_content.assert_called_once()
