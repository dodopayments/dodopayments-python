# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

import datetime
from typing import List, Optional

from .._models import BaseModel

__all__ = ["ModerationRetrieveUsageResponse", "Daily", "TestScreens"]


class Daily(BaseModel):
    date: datetime.date
    """The UTC day."""

    screens: int
    """Billable screens on that day."""


class TestScreens(BaseModel):
    __test__ = False
    """Your real test-mode screens for this week.

    Null in live mode, and when test mode has no
    real screens at this time.
    """
    remaining: int
    """The real test-mode screens that remain this week."""

    resets_at: datetime.datetime
    """The start of the next week, Monday at 00:00 UTC. `used` then starts at 0 again."""

    used: int
    """The real test-mode screens that you used this week.

    A screen in progress also counts. A screen that returns an error does not count.
    """

    weekly_limit: int
    """The number of real test-mode screens for each week."""


class ModerationRetrieveUsageResponse(BaseModel):
    """Your moderation usage."""

    daily: List[Daily]
    """Your billable screens per UTC day for the last 30 days, charged or not.

    A day with no screens is not in the list.
    """

    screens_to_next_block: int
    """Billable screens still needed to fill the next block of 1000.

    A full block is charged within one hour, so this value is 1000 when your
    unbilled screens fill whole blocks.
    """

    test_screens: Optional[TestScreens] = None
    """Your real test-mode screens for this week.

    Null in live mode, and when test mode has no real screens at this time.
    """

    unbilled_screens: int
    """Billable screens that Dodo Payments has not charged for yet."""
