# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel
from .me_credential import MeCredential

__all__ = ["MeResponse"]


class MeResponse(BaseModel):
    business_id: str

    credential: MeCredential

    live_mode: bool
    """True when the request is in live mode."""

    business_name: Optional[str] = None
