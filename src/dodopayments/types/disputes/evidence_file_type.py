# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal, TypeAlias

__all__ = ["EvidenceFileType"]

EvidenceFileType: TypeAlias = Literal[
    "receipt",
    "customer_communication",
    "shipping_documentation",
    "service_documentation",
    "refund_policy",
    "cancellation_policy",
    "terms_of_service",
    "access_activity_log",
    "other",
]
