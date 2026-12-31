# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["UpsellFunnelRetrieveProductOptionsParams"]


class UpsellFunnelRetrieveProductOptionsParams(TypedDict, total=False):
    upgrade_from: str
    """The trigger product of an upgrade offer.

    The response then has `upgrade_products`.
    """
