from google.cloud import storage
import os
import uuid

def upload_html(html_content: str) -> str:
    bucket_name = os.environ.get("GCS_BUCKET_NAME")
    if not bucket_name:
        raise ValueError("GCS_BUCKET_NAME environment variable not set.")

    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    
    file_name = f"{str(uuid.uuid4())}.html"
    blob = bucket.blob(file_name)
    
    blob.upload_from_string(html_content, content_type='text/html')
    
    return blob.public_url
