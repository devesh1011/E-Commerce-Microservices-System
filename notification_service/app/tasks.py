from .celery_app import celery_app
from .email_service import email_service


@celery_app.task
def send_order_confirmation_email(to_email: str, order_id: str, order_details: dict):
    """
    Async task to send order confirmation email
    """
    return email_service.send_order_confirmation(to_email, order_id, order_details)


@celery_app.task
def send_password_reset_email(to_email: str, reset_token: str):
    """
    Async task to send password reset email
    """
    return email_service.send_password_reset(to_email, reset_token)


@celery_app.task
def send_welcome_email(to_email: str, username: str):
    """
    Async task to send welcome email to new users
    """
    return email_service.send_welcome_email(to_email, username)


@celery_app.task
def send_shipping_notification_email(
    to_email: str, order_id: str, tracking_number: str
):
    """
    Async task to send shipping notification email
    """
    return email_service.send_shipping_notification(to_email, order_id, tracking_number)


@celery_app.task
def send_custom_email(to_email: str, subject: str, body: str, html_body: str = None):
    """
    Async task to send custom email
    """
    return email_service.send_email(to_email, subject, body, html_body)
