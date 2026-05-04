import os

APP_NAME = os.getenv("APP_NAME", "Raafi Coffee Atelier")
APP_SECRET_KEY = os.getenv("APP_SECRET_KEY", "dev-secret-key")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
AWS_ENDPOINT_URL = os.getenv("AWS_ENDPOINT_URL", "http://localhost:4566")

S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "modern-coffee-receipts")
SQS_QUEUE_NAME = os.getenv("SQS_QUEUE_NAME", "modern-coffee-orders")
MENU_TABLE_NAME = os.getenv("MENU_TABLE_NAME", "ModernCoffeeMenu")
ORDERS_TABLE_NAME = os.getenv("ORDERS_TABLE_NAME", "ModernCoffeeOrders")
USERS_TABLE_NAME = os.getenv("USERS_TABLE_NAME", "ModernCoffeeUsers")

DEFAULT_ADMIN_USERNAME = os.getenv("DEFAULT_ADMIN_USERNAME", "admin")
DEFAULT_ADMIN_PASSWORD = os.getenv("DEFAULT_ADMIN_PASSWORD", "admin123")
