# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel
from .evidence_file_type import EvidenceFileType

__all__ = ["DisputeEvidenceFile"]


class DisputeEvidenceFile(BaseModel):
    """A file of the evidence in a response."""

    file_id: str
    """The ID of the file. Only the dashboard can download the file."""

    content_type: Optional[str] = None
    """The content type of the file, for example `application/pdf`.

    Null for a file of an evidence from before the file list.
    """

    evidence_type: Optional[EvidenceFileType] = None
    """The type of the file."""

    file_name: Optional[str] = None
    """The file name. Null for a file of an evidence from before the file list."""

    size_bytes: Optional[int] = None
    """The size of the file in bytes.

    Null for a file of an evidence from before the file list.
    """
