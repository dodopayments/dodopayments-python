from __future__ import annotations

import re
from typing import TYPE_CHECKING, Any, Optional
from datetime import datetime

from ._utils import is_list
from ._models import BaseModel

# The lookbehind keeps the time linear for a long header.
SIGNATURE = re.compile(r"(?<!\w)v\w+,[\w+/=]+")


class UnknownWebhookEvent(BaseModel):
    """A webhook event of a type that this version of the SDK does not know."""

    type: Optional[str] = None
    """The event type"""

    business_id: Optional[str] = None
    """The business identifier"""

    timestamp: Optional[datetime] = None
    """The timestamp of when the event occurred"""

    if TYPE_CHECKING:
        # Stub to indicate that arbitrary properties are accepted.
        def __getattr__(self, attr: str) -> object: ...


def webhook_headers(headers: Any) -> dict[str, str]:
    """Return the webhook headers with lowercase names and one value for each name.

    A proxy can split the signature header into several lines, or join them with commas. Here, one value
    holds all signatures, separated by spaces.
    """
    lines: dict[str, list[str]] = {}
    for name, value in headers.items() if hasattr(headers, "items") else headers:
        if value is not None and name.lower().startswith("webhook-"):
            values = value if is_list(value) else [value]
            lines.setdefault(name.lower(), []).extend(str(item) for item in values)

    result = {name: values[0] for name, values in lines.items() if values}
    signatures = SIGNATURE.findall(" ".join(lines.get("webhook-signature", [])))
    if signatures:
        result["webhook-signature"] = " ".join(signatures)
    return result
