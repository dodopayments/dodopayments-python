# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime

from ..._models import BaseModel

__all__ = ["EvidenceFileUpload"]


class EvidenceFileUpload(BaseModel):
    """The upload URL of one evidence file."""

    expires_at: datetime
    """The time after which the upload URL is not valid."""

    file_id: str
    """The ID of the evidence file.

    Put this ID in `files` of `POST /disputes/{dispute_id}/challenge`.
    """

    upload_url: str
    """
    Send the file bytes to this URL with an HTTP PUT request before `expires_at`.
    The file must be a PDF, JPG, PNG or ZIP file of a maximum of 5 MB.
    """
