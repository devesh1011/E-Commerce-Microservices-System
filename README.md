# Ecommerce Microservices

A microservices-based ecommerce platform built with FastAPI, PostgreSQL, Redis, and Docker.

## Architecture

This project consists of the following microservices:

- **User Service** (Port 8080): Handles user authentication and management
- **Product Service** (Port 8081): Manages product catalog and inventory
- **Order Service** (Port 8082): Processes orders and manages order lifecycle
- **Notification Service** (Port 8083): Handles email notifications using SendGrid and Celery

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **Cache/Message Broker**: Redis
- **Async Tasks**: Celery
- **Email Service**: SendGrid
- **Containerization**: Docker & Docker Compose
- **API Documentation**: Swagger/OpenAPI

## Prerequisites

- Docker and Docker Compose
- Python 3.10+ (for local development)
- SendGrid account and API key

## Quick Start

1. Clone the repository:

```bash
git clone <repository-url>
cd ecommerce-microservices
```

2. Set up environment variables:

```bash
# Create .env file or set environment variables
export SENDGRID_API_KEY='your_sendgrid_api_key'
```

3. Start all services:

```bash
docker-compose up --build
```

4. Access the services:

- User Service: http://localhost:8080
- Product Service: http://localhost:8081
- Order Service: http://localhost:8082
- Notification Service: http://localhost:8083
- API Documentation: http://localhost:8080/docs (for user service)

## Development Setup

### Individual Service Development

1. Start PostgreSQL and Redis:

```bash
docker-compose up postgres redis
```

2. Install dependencies for a specific service:

```bash
cd notification-service
pip install -r requirements.txt
```

3. Run the service:

```bash
# For notification service
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

### Running Celery Workers

For services that use Celery (like notification service):

```bash
# Start Celery worker
celery -A app.celery_app worker --loglevel=info

# Start Celery beat (for scheduled tasks)
celery -A app.celery_app beat --loglevel=info
```

## API Endpoints

### User Service

- `POST /register` - Register new user
- `POST /login` - User login
- `GET /users/me` - Get current user info
- `PUT /users/me` - Update user info

### Product Service

- `GET /products` - List products
- `POST /products` - Create product
- `GET /products/{id}` - Get product details
- `PUT /products/{id}` - Update product
- `DELETE /products/{id}` - Delete product

### Order Service

- `POST /orders` - Create order
- `GET /orders` - List user orders
- `GET /orders/{id}` - Get order details
- `PUT /orders/{id}/status` - Update order status

### Notification Service

- `POST /api/v1/send-email` - Send custom email
- `POST /api/v1/send-order-confirmation` - Send order confirmation
- `POST /api/v1/send-password-reset` - Send password reset email
- `POST /api/v1/send-welcome-email` - Send welcome email
- `POST /api/v1/send-shipping-notification` - Send shipping notification

## Database Schema

The application uses PostgreSQL with separate databases for each service:

- `users` database for user service
- `products` database for product service
- `orders` database for order service

Database migrations are handled automatically by SQLAlchemy.

## Environment Variables

Create a `.env` file in the root directory:

```env
# SendGrid Configuration
SENDGRID_API_KEY=your_sendgrid_api_key_here
FROM_EMAIL=noreply@yourdomain.com

# Database Configuration
POSTGRES_USER=devesh1011
POSTGRES_PASSWORD=your_password
POSTGRES_DB=ecommerce

# JWT Configuration
JWT_SECRET=your_jwt_secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Testing

### Unit Tests

```bash
# Run tests for a specific service
cd user-service
python -m pytest
```

### API Testing

Use the built-in Swagger documentation or tools like Postman to test the APIs.

### Email Testing

```bash
cd notification-service
python test_email.py
```

## Deployment

### Docker Deployment

```bash
# Build and run all services
docker-compose up --build -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Production Considerations

1. **Security**:

   - Use strong passwords and secrets
   - Enable HTTPS/SSL
   - Implement rate limiting
   - Use environment variables for sensitive data

2. **Monitoring**:

   - Add health checks
   - Implement logging
   - Set up monitoring dashboards

3. **Scaling**:
   - Use load balancers
   - Implement database connection pooling
   - Consider using Redis clusters

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License.
