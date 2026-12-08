# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .product_translation import ProductTranslation

__all__ = ["ProductTranslationsListResponse"]


class ProductTranslationsListResponse(BaseModel):
    """The translations of a product."""

    items: List[ProductTranslation]
