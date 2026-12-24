# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import TypedDict

from .disputes.evidence_file_input_param import EvidenceFileInputParam

__all__ = ["DisputeChallengeParams"]


class DisputeChallengeParams(TypedDict, total=False):
    files: Optional[Iterable[EvidenceFileInputParam]]
    """The files of the evidence, a maximum of 10.

    Each file must be a PDF, JPG, PNG or ZIP file of 5 MB or less. Get each
    `file_id` from `POST /disputes/{dispute_id}/evidence-files`.
    """

    product_service_details: Optional[str]
    """Details about the product or the service."""

    product_type: Optional[str]
    """The type of the product or of the service."""

    reason_to_win: Optional[str]
    """The reason that the merchant gives to win the dispute."""

    remarks: Optional[str]
    """Remarks about the evidence."""
