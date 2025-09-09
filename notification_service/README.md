# Notification Service

This is the notification service for the ecommerce microservices platform. It handles email notifications asynchronously using Celery, Redis, and SendGrid.

## Features

- Send custom emails
- Order confirmation emails
- Password reset emails
- Welcome emails for new users
- Shipping notification emails
- Async processing with Celery

## API Endpoints

### Send Custom Email

```
POST /api/v1/send-email
```

Request body:

```json
{
  "to_email": "user@example.com",
  "subject": "Test Subject",
  "body": "Plain text body",
  "html_body": "<p>HTML body</p>"
}
```

### Send Order Confirmation

```
POST /api/v1/send-order-confirmation
```

Request body:

```json
{
  "to_email": "user@example.com",
  "order_id": "12345",
  "order_details": {
    "total": 99.99,
    "items": ["item1", "item2"]
  }
}
```

### Send Password Reset

```
POST /api/v1/send-password-reset
```

Request body:

```json
{
  "to_email": "user@example.com",
  "reset_token": "abc123"
}
```

### Send Welcome Email

```
POST /api/v1/send-welcome-email
```

Request body:

```json
{
  "to_email": "user@example.com",
  "username": "john_doe"
}
```

### Send Shipping Notification

```
POST /api/v1/send-shipping-notification
```

Request body:

```json
{
  "to_email": "user@example.com",
  "order_id": "12345",
  "tracking_number": "TR123456789"
}
```

## Environment Variables

Create a `.env` file with the following variables:

```env
# SendGrid Configuration
SENDGRID_API_KEY=your_sendgrid_api_key_here
FROM_EMAIL=noreply@yourdomain.com

# Celery Configuration
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0

# Service URLs
ORDER_SERVICE_URL=http://order-service:8080
```

## Running the Service

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start Redis (if not using Docker):

```bash
redis-server
```

3. Start Celery worker:

```bash
celery -A app.celery_app worker --loglevel=info
```

4. Start the FastAPI server:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

## Testing the Email Service

To test the email service:

1. Set your SendGrid API key:

```bash
export SENDGRID_API_KEY='your_sendgrid_api_key'
export FROM_EMAIL='your-verified-email@domain.com'
```

2. Run the test script:

```bash
python test_email.py
```

3. Or test the API endpoints using curl:

```bash
curl -X POST "http://localhost:8080/api/v1/send-email" \
     -H "Content-Type: application/json" \
     -d '{
       "to_email": "test@example.com",
       "subject": "Test Email",
       "body": "This is a test email",
       "html_body": "<h1>Test Email</h1><p>This is a test email</p>"
     }'
```

## SendGrid Setup

1. Create a SendGrid account at https://sendgrid.com
2. Generate an API key from the SendGrid dashboard
3. Verify your sender email/domain in SendGrid
4. Set the `SENDGRID_API_KEY` and `FROM_EMAIL` environment variables

## Using with Docker Compose

The service is configured to work with the main docker-compose.yml file. Make sure to set the environment variables in the docker-compose.yml or create a .env file.

## Email Templates

The service includes pre-built email templates for:

- Order confirmations
- Password resets
- Welcome messages
- Shipping notifications

All emails support both plain text and HTML formats.
