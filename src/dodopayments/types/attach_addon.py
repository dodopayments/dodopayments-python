# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["AttachAddon"]


class AttachAddon(BaseModel):
    addon_id: str

    quantity: int
    """Number of units of this addon."""
