# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .country_code import CountryCode

__all__ = [
    "UpsellOfferConditionParam",
    "OneClickAvailable",
    "CountryIn",
    "CountryInParams",
    "ProductBoughtIn",
    "ProductBoughtInParams",
]


class OneClickAvailable(TypedDict, total=False):
    """The customer can pay for the offer with one click."""

    kind: Required[Literal["one_click_available"]]

    params: Required[object]
    """The customer can pay for the offer with one click."""


class CountryInParams(TypedDict, total=False):
    """The billing country of the first payment is one of `countries`."""

    countries: Required[List[CountryCode]]


class CountryIn(TypedDict, total=False):
    """The billing country of the first payment is one of `countries`."""

    kind: Required[Literal["country_in"]]

    params: Required[CountryInParams]
    """The billing country of the first payment is one of `countries`."""


class ProductBoughtInParams(TypedDict, total=False):
    """The first payment has one of `product_ids`.

    The funnel trigger must be a collection.
    """

    product_ids: Required[SequenceNotStr[str]]


class ProductBoughtIn(TypedDict, total=False):
    """The first payment has one of `product_ids`.

    The funnel trigger must be a collection.
    """

    kind: Required[Literal["product_bought_in"]]

    params: Required[ProductBoughtInParams]
    """The first payment has one of `product_ids`.

    The funnel trigger must be a collection.
    """


UpsellOfferConditionParam: TypeAlias = Union[OneClickAvailable, CountryIn, ProductBoughtIn]
