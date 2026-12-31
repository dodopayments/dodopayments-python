# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel
from .upsell_report_edge import UpsellReportEdge
from .upsell_report_offer import UpsellReportOffer

__all__ = ["UpsellReport"]


class UpsellReport(BaseModel):
    """The result of one version of a funnel."""

    edges: List[UpsellReportEdge]
    """The paths of the customers. An edge with no customer is not in the list."""

    journeys: int
    """How many journeys started in the date range."""

    offers: List[UpsellReportOffer]
    """Each offer of the version, the first offer first."""

    version_no: int
