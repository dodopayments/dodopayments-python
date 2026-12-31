# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel
from .country_code import CountryCode

__all__ = [
    "UpsellOfferCondition",
    "OneClickAvailable",
    "CountryIn",
    "CountryInParams",
    "ProductBoughtIn",
    "ProductBoughtInParams",
]


class OneClickAvailable(BaseModel):
    """The customer can pay for the offer with one click."""

    kind: Literal["one_click_available"]

    params: object
    """The customer can pay for the offer with one click."""


class CountryInParams(BaseModel):
    """The billing country of the first payment is one of `countries`."""

    countries: List[CountryCode]


class CountryIn(BaseModel):
    """The billing country of the first payment is one of `countries`."""

    kind: Literal["country_in"]

    params: CountryInParams
    """The billing country of the first payment is one of `countries`."""


class ProductBoughtInParams(BaseModel):
    """The first payment has one of `product_ids`.

    The funnel trigger must be a collection.
    """

    product_ids: List[str]


class ProductBoughtIn(BaseModel):
    """The first payment has one of `product_ids`.

    The funnel trigger must be a collection.
    """

    kind: Literal["product_bought_in"]

    params: ProductBoughtInParams
    """The first payment has one of `product_ids`.

    The funnel trigger must be a collection.
    """


UpsellOfferCondition: TypeAlias = Annotated[
    Union[OneClickAvailable, CountryIn, ProductBoughtIn], PropertyInfo(discriminator="kind")
]
