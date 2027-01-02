# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["CustomerAttachParams"]


class CustomerAttachParams(TypedDict, total=False):
    customer_ids: Required[SequenceNotStr[str]]
    """Customer IDs to attach (1..=1000). All must exist in the caller's business."""
