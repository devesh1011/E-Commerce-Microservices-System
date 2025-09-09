from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any


class EmailRequest(BaseModel):
    to_email: EmailStr
    subject: str
    body: str
    html_body: Optional[str] = None


class OrderConfirmationRequest(BaseModel):
    to_email: EmailStr
    order_id: str
    order_details: Dict[str, Any]


class PasswordResetRequest(BaseModel):
    to_email: EmailStr
    reset_token: str


class WelcomeEmailRequest(BaseModel):
    to_email: EmailStr
    username: str


class ShippingNotificationRequest(BaseModel):
    to_email: EmailStr
    order_id: str
    tracking_number: str


class EmailResponse(BaseModel):
    success: bool
    message: str
    task_id: Optional[str] = None
