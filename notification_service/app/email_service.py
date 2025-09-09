import sendgrid
import os
from sendgrid.helpers.mail import Email, To, Content, Mail
from typing import Optional


class EmailService:
    def __init__(self):
        self.api_key = os.getenv("SENDGRID_API_KEY")
        self.from_email = os.getenv("FROM_EMAIL", "noreply@yourdomain.com")
        self.sg = (
            sendgrid.SendGridAPIClient(api_key=self.api_key) if self.api_key else None
        )

    def send_email(
        self, to_email: str, subject: str, body: str, html_body: Optional[str] = None
    ) -> bool:
        """
        Send an email using SendGrid
        """
        if not self.sg:
            print("SendGrid API key not configured")
            return False

        try:
            from_email = Email(self.from_email)
            to_email_obj = To(to_email)
            subject_obj = subject

            # Create mail object
            mail = Mail(from_email, to_email_obj, subject_obj, None)

            # Add plain text content
            mail.add_content(Content("text/plain", body))

            # Add HTML content if provided
            if html_body:
                mail.add_content(Content("text/html", html_body))

            # Send email
            response = self.sg.client.mail.send.post(request_body=mail.get())

            if response.status_code in [200, 201, 202]:
                print(f"Email sent successfully to {to_email}")
                return True
            else:
                print(f"Failed to send email: {response.status_code} - {response.body}")
                return False

        except Exception as e:
            print(f"Failed to send email: {e}")
            return False

    def send_order_confirmation(
        self, to_email: str, order_id: str, order_details: dict
    ) -> bool:
        """
        Send order confirmation email
        """
        subject = f"Order Confirmation - Order #{order_id}"

        body = f"""
        Dear Customer,

        Thank you for your order! Your order #{order_id} has been successfully placed.

        Order Details:
        {order_details}

        We will send you another email when your order ships.

        Best regards,
        Ecommerce Team
        """

        html_body = f"""
        <html>
        <body>
            <h2>Order Confirmation</h2>
            <p>Dear Customer,</p>
            <p>Thank you for your order! Your order <strong>#{order_id}</strong> has been successfully placed.</p>

            <h3>Order Details:</h3>
            <pre>{order_details}</pre>

            <p>We will send you another email when your order ships.</p>

            <p>Best regards,<br>Ecommerce Team</p>
        </body>
        </html>
        """

        return self.send_email(to_email, subject, body, html_body)

    def send_password_reset(self, to_email: str, reset_token: str) -> bool:
        """
        Send password reset email
        """
        subject = "Password Reset Request"

        reset_link = f"http://localhost:3000/reset-password?token={reset_token}"

        body = f"""
        Dear User,

        You have requested to reset your password. Click the link below to reset it:

        {reset_link}

        This link will expire in 24 hours.

        If you didn't request this, please ignore this email.

        Best regards,
        Ecommerce Team
        """

        html_body = f"""
        <html>
        <body>
            <h2>Password Reset Request</h2>
            <p>Dear User,</p>
            <p>You have requested to reset your password. Click the link below to reset it:</p>

            <p><a href="{reset_link}">Reset Password</a></p>

            <p>This link will expire in 24 hours.</p>

            <p>If you didn't request this, please ignore this email.</p>

            <p>Best regards,<br>Ecommerce Team</p>
        </body>
        </html>
        """

        return self.send_email(to_email, subject, body, html_body)

    def send_welcome_email(self, to_email: str, username: str) -> bool:
        """
        Send welcome email to new users
        """
        subject = "Welcome to Our Ecommerce Platform!"

        body = f"""
        Dear {username},

        Welcome to our ecommerce platform! We're excited to have you as part of our community.

        You can now:
        - Browse our products
        - Place orders
        - Track your orders
        - Manage your account

        Start shopping now!

        Best regards,
        Ecommerce Team
        """

        html_body = f"""
        <html>
        <body>
            <h2>Welcome to Our Ecommerce Platform!</h2>
            <p>Dear {username},</p>
            <p>Welcome to our ecommerce platform! We're excited to have you as part of our community.</p>

            <p>You can now:</p>
            <ul>
                <li>Browse our products</li>
                <li>Place orders</li>
                <li>Track your orders</li>
                <li>Manage your account</li>
            </ul>

            <p><a href="http://localhost:3000">Start shopping now!</a></p>

            <p>Best regards,<br>Ecommerce Team</p>
        </body>
        </html>
        """

        return self.send_email(to_email, subject, body, html_body)

    def send_shipping_notification(
        self, to_email: str, order_id: str, tracking_number: str
    ) -> bool:
        """
        Send shipping notification email
        """
        subject = f"Your Order #{order_id} Has Been Shipped"

        body = f"""
        Dear Customer,

        Great news! Your order #{order_id} has been shipped.

        Tracking Number: {tracking_number}

        You can track your package using the tracking number above.

        Thank you for shopping with us!

        Best regards,
        Ecommerce Team
        """

        html_body = f"""
        <html>
        <body>
            <h2>Your Order Has Been Shipped</h2>
            <p>Dear Customer,</p>
            <p>Great news! Your order <strong>#{order_id}</strong> has been shipped.</p>

            <p><strong>Tracking Number:</strong> {tracking_number}</p>

            <p>You can track your package using the tracking number above.</p>

            <p>Thank you for shopping with us!</p>

            <p>Best regards,<br>Ecommerce Team</p>
        </body>
        </html>
        """

        return self.send_email(to_email, subject, body, html_body)


# Global instance
email_service = EmailService()
