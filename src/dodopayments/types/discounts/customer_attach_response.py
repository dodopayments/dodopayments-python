# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .discount_customer import DiscountCustomer

__all__ = ["CustomerAttachResponse"]


class CustomerAttachResponse(BaseModel):
    items: List[DiscountCustomer]
