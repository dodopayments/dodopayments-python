"""The webhook test vectors that all SDKs share."""

from __future__ import annotations

import json
from typing import Any, Dict, List, Tuple
from pathlib import Path
from datetime import datetime, timezone, timedelta
from email.message import Message

import standardwebhooks

VECTORS: Dict[str, Any] = json.loads(Path(__file__).with_suffix(".json").read_text())
KEY: str = VECTORS["key"]
CASES: List[Dict[str, Any]] = VECTORS["cases"]


def sign(case: Dict[str, Any]) -> Tuple[str, Any]:
    """Return the payload and the headers of a case. The headers are an object that can hold a name twice."""
    payload: str = case.get("payload", VECTORS["payload"])
    timestamp = datetime.now(tz=timezone.utc) + timedelta(seconds=case["timestamp_offset_seconds"])
    hook = standardwebhooks.Webhook(KEY)
    values = {
        "{timestamp}": str(int(timestamp.timestamp())),
        "{signature}": hook.sign(msg_id="msg_1", timestamp=timestamp, data=payload),
        "{wrong_signature}": hook.sign(msg_id="msg_1", timestamp=timestamp, data="other"),
    }
    headers = Message()
    for name, value in case["headers"]:
        for placeholder, replacement in values.items():
            value = value.replace(placeholder, replacement)
        headers.add_header(name, value)
    return payload, headers
