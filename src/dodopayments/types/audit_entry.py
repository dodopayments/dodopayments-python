# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AuditEntry", "Actor", "Context", "Device", "IP", "Request", "Error", "Response"]


class Actor(BaseModel):
    type: Literal["merchant_user", "api_key", "oauth_client", "customer", "dodo_team", "system", "connected_account"]
    """The type of the Actor of an Audit Entry."""

    credential_id: Optional[str] = None
    """The ID of the API key or of the OAuth client."""

    credential_name: Optional[str] = None

    customer_id: Optional[str] = None

    email: Optional[str] = None
    """For a `customer` Actor, the email of the customer."""

    name: Optional[str] = None

    role: Optional[str] = None


class Context(BaseModel):
    business_id: str

    brand_id: Optional[str] = None

    live_mode: Optional[bool] = None
    """Null for an entry with no mode. Such an entry is in each mode."""


class Device(BaseModel):
    id: Optional[str] = None
    """A hash of the Device ID."""

    user_agent: Optional[str] = None


class IP(BaseModel):
    """The client IP address and its location."""

    address: Optional[str] = None

    city: Optional[str] = None

    country: Optional[str] = None

    latitude: Optional[float] = None

    longitude: Optional[float] = None


class Request(BaseModel):
    body_bytes: int
    """The size of the request body in bytes."""

    id: Optional[str] = None
    """The request ID."""

    body: Optional[str] = None
    """Only the detail route gives this field. Null for an entry with no stored body."""

    endpoint: Optional[str] = None

    headers: Optional[object] = None
    """Only the detail route gives this field.

    Null for an entry with no stored headers.
    """

    method: Optional[str] = None
    """Null for an entry with no request."""


class Error(BaseModel):
    """Null for an entry with no error."""

    code: Optional[str] = None

    message: Optional[str] = None


class Response(BaseModel):
    """Null for an entry with no recorded response."""

    body_bytes: int
    """The size of the response body in bytes."""

    http_status: int

    body: Optional[str] = None
    """Only the detail route gives this field. Null for an entry with no stored body."""

    headers: Optional[object] = None
    """Only the detail route gives this field.

    Null for an entry with no stored headers.
    """


class AuditEntry(BaseModel):
    """One Audit Entry. A text field with no value is null."""

    id: str

    action: str
    """The name of the operation, for example `create_refund`."""

    actor: Actor

    category: str

    changes: object
    """The fields that the action changed, each with its value before and after."""

    context: Context

    created_at: datetime
    """The time of the request or of the event, in UTC."""

    device: Device

    ip: IP
    """The client IP address and its location."""

    log: Literal["security", "audit"]
    """The log that holds an Audit Entry."""

    object_ids: List[str]
    """The IDs of the objects of the action."""

    request: Request

    status: Literal["pending", "succeeded", "failed", "interrupted"]
    """The status that a read shows. The table stores `interrupted` as `pending`."""

    summary: str
    """One sentence that gives the action of the Actor."""

    surface: Literal[
        "dashboard", "api", "mcp", "sentra", "customer_portal", "dodo_internal", "system", "connected_account_portal"
    ]
    """The Surface of an Audit Entry."""

    error: Optional[Error] = None
    """Null for an entry with no error."""

    response: Optional[Response] = None
    """Null for an entry with no recorded response."""
