# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal, TypeAlias

__all__ = ["UpsellStepOutcome"]

UpsellStepOutcome: TypeAlias = Literal[
    "shown", "skipped", "paying", "processing", "accepted", "declined", "timed_out", "failed"
]
