# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .credential_kind import CredentialKind

__all__ = ["MeCredential"]


class MeCredential(BaseModel):
    allowed_cidrs: List[str]
    """The IP ranges that can use the credential. Empty means no IP limit."""

    scopes: List[str]

    type: CredentialKind
    """The kind of credential that a bearer token is."""

    id: Optional[str] = None
    """
    The prefix of an API key, the grant ID of an OAuth token, or the token reference
    of a workload token.
    """

    created_at: Optional[datetime] = None
    """Absent for an OAuth token and a workload token."""

    expires_at: Optional[datetime] = None
    """The time when the credential stops working."""

    name: Optional[str] = None

    never_expires: Optional[bool] = None
    """True for an API key with no chosen expiry.

    Absent for an OAuth token and a workload token.
    """
