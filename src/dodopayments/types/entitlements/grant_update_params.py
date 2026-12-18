# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["GrantUpdateParams", "LicenseKey"]


class GrantUpdateParams(TypedDict, total=False):
    id: Required[str]

    license_key: Optional[LicenseKey]
    """The fields of the license key of the grant."""

    subscription_id: Optional[str]
    """Links the grant and its license key to a subscription of the same customer.

    The subscription then turns the key off and on, and Dodo makes no second key for
    it. You cannot send `null`.
    """


class LicenseKey(TypedDict, total=False):
    """The fields of the license key of the grant."""

    external_license_id: Optional[str]
    """The ID of the license key on the platform that you used before Dodo.

    It must be unique in your business. Use `null` to remove the ID, or omit this
    field to leave it unchanged.
    """
