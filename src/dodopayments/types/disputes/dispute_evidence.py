# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from ..._models import BaseModel
from .dispute_evidence_file import DisputeEvidenceFile

__all__ = ["DisputeEvidence"]


class DisputeEvidence(BaseModel):
    id: str
    """Unique identifier for the evidence record"""

    created_at: datetime
    """When the evidence was created"""

    files: List[DisputeEvidenceFile]
    """The files of the evidence.

    For an evidence from before the file list, the files are `evidence_doc_id` and
    `access_log_id`.
    """

    access_log_id: Optional[str] = None
    """UUID of the access log"""

    dispute_id: Optional[str] = None
    """The dispute ID this evidence is associated with"""

    evidence_doc_id: Optional[str] = None
    """UUID of the evidence document"""

    product_service_details: Optional[str] = None
    """Details about the product or service"""

    product_type: Optional[str] = None
    """Product type"""

    reason_to_win: Optional[str] = None
    """Reason why the merchant believes they should win the dispute"""

    remarks: Optional[str] = None
    """Remarks about the evidence"""
