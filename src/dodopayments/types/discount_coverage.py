# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DiscountCoverage"]


class DiscountCoverage(BaseModel):
    """The lines that one code of the cart covers."""

    code: str

    covers: Literal["all", "some"]
    """Whether a code covers all the lines of its scope."""
