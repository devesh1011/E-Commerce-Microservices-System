from fastapi import APIRouter, HTTPException
from . import schemas, tasks

router = APIRouter()


@router.post("/send-email", response_model=schemas.EmailResponse)
async def send_custom_email(request: schemas.EmailRequest):
    """
    Send a custom email
    """
    try:
        task = tasks.send_custom_email.delay(
            request.to_email, request.subject, request.body, request.html_body
        )
        return schemas.EmailResponse(
            success=True, message="Email queued successfully", task_id=task.id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to queue email: {str(e)}")


@router.post("/send-order-confirmation", response_model=schemas.EmailResponse)
async def send_order_confirmation(request: schemas.OrderConfirmationRequest):
    """
    Send order confirmation email
    """
    try:
        task = tasks.send_order_confirmation_email.delay(
            request.to_email, request.order_id, request.order_details
        )
        return schemas.EmailResponse(
            success=True,
            message="Order confirmation email queued successfully",
            task_id=task.id,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to queue email: {str(e)}")


@router.post("/send-password-reset", response_model=schemas.EmailResponse)
async def send_password_reset(request: schemas.PasswordResetRequest):
    """
    Send password reset email
    """
    try:
        task = tasks.send_password_reset_email.delay(
            request.to_email, request.reset_token
        )
        return schemas.EmailResponse(
            success=True,
            message="Password reset email queued successfully",
            task_id=task.id,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to queue email: {str(e)}")


@router.post("/send-welcome-email", response_model=schemas.EmailResponse)
async def send_welcome_email(request: schemas.WelcomeEmailRequest):
    """
    Send welcome email to new users
    """
    try:
        task = tasks.send_welcome_email.delay(request.to_email, request.username)
        return schemas.EmailResponse(
            success=True, message="Welcome email queued successfully", task_id=task.id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to queue email: {str(e)}")


@router.post("/send-shipping-notification", response_model=schemas.EmailResponse)
async def send_shipping_notification(request: schemas.ShippingNotificationRequest):
    """
    Send shipping notification email
    """
    try:
        task = tasks.send_shipping_notification_email.delay(
            request.to_email, request.order_id, request.tracking_number
        )
        return schemas.EmailResponse(
            success=True,
            message="Shipping notification email queued successfully",
            task_id=task.id,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to queue email: {str(e)}")


@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "service": "notification-service"}
