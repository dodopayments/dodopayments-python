# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["UpsellUpgradeProduct"]


class UpsellUpgradeProduct(BaseModel):
    product_id: str

    name: Optional[str] = None
