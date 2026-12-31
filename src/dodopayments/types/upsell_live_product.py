# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["UpsellLiveProduct"]


class UpsellLiveProduct(BaseModel):
    funnel_id: str

    funnel_name: str

    product_id: str

    collection_id: Optional[str] = None
    """The trigger collection, when the funnel holds the product through a collection."""
