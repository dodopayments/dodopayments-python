# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["UpsellFunnelUpdateParams"]


class UpsellFunnelUpdateParams(TypedDict, total=False):
    name: Required[str]
    """The name that the merchant sees. Customers do not see it."""
