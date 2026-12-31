# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["UpsellLiveCollection"]


class UpsellLiveCollection(BaseModel):
    collection_id: str

    funnel_id: str

    funnel_name: str
