from pathlib import PurePosixPath
from uuid import uuid4
from django.core.files.storage import default_storage
from rest_framework.exceptions import ValidationError

class DocumentStorageService:
    """Stores validated private documents using local storage or S3 via Django's storage backend."""
    allowed_content_types = {"application/pdf", "image/jpeg", "image/png"}
    max_size_bytes = 10 * 1024 * 1024

    @classmethod
    def save(cls, uploaded_file, namespace: str) -> str:
        if uploaded_file.content_type not in cls.allowed_content_types:
            raise ValidationError("Only PDF, JPEG, and PNG documents are accepted.")
        if uploaded_file.size > cls.max_size_bytes:
            raise ValidationError("Document size may not exceed 10 MB.")
        extension = PurePosixPath(uploaded_file.name).suffix.lower()
        if not extension:
            raise ValidationError("Document must include a file extension.")
        name = f"{namespace}/{uuid4()}{extension}"
        return default_storage.save(name, uploaded_file)

    @staticmethod
    def url(name: str) -> str:
        return default_storage.url(name)
