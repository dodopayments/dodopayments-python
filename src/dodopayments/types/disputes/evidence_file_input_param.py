# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .evidence_file_type import EvidenceFileType

__all__ = ["EvidenceFileInputParam"]


class EvidenceFileInputParam(TypedDict, total=False):
    """A file of the evidence in the request."""

    file_id: Required[str]
    """
    The ID of the uploaded file, from `POST /disputes/{dispute_id}/evidence-files`
    or `POST /dashboard/private-files`.
    """

    file_name: Required[str]
    """The file name to show, for example `receipt.pdf`."""

    evidence_type: Optional[EvidenceFileType]
    """The type of the file."""
