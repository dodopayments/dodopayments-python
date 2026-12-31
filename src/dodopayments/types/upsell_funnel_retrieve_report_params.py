# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["UpsellFunnelRetrieveReportParams"]


class UpsellFunnelRetrieveReportParams(TypedDict, total=False):
    from_: Annotated[Union[str, datetime], PropertyInfo(alias="from", format="iso8601")]
    """The report counts the journeys that started at or after this time.

    The default is 30 days before `to`.
    """

    to: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The end of the date range.

    The default is now, and a later time counts as now. The range can have a maximum
    of 366 days.
    """

    version: int
    """The number of a published version. The default is the live version."""
