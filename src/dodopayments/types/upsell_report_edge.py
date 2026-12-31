# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["UpsellReportEdge"]


class UpsellReportEdge(BaseModel):
    count: int

    from_: str = FieldInfo(alias="from")
    """`start` or an offer ID."""

    to: str
    """An offer ID, `ended`, or `open` for an offer with no result at this time."""

    outcome: Optional[str] = None
    """
    The result of the offer `from`: `accepted`, `declined`, `timed_out`, `skipped`,
    `failed` or `open`. `null` when `from` is `start`.
    """
