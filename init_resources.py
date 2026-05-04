import time
from decimal import Decimal
from botocore.exceptions import ClientError, EndpointConnectionError
from werkzeug.security import generate_password_hash

from aws_clients import dynamodb_client, dynamodb_resource, s3_client, sqs_client
from config import (
    DEFAULT_ADMIN_PASSWORD,
    DEFAULT_ADMIN_USERNAME,
    MENU_TABLE_NAME,
    ORDERS_TABLE_NAME,
    S3_BUCKET_NAME,
    SQS_QUEUE_NAME,
    USERS_TABLE_NAME,
)


def wait_for_localstack(max_attempts=45):
    print("Menunggu LocalStack...")
    s3 = s3_client()
    for attempt in range(1, max_attempts + 1):
        try:
            s3.list_buckets()
            return
        except (EndpointConnectionError, ClientError) as exc:
            print(f"LocalStack belum siap ({attempt}/{max_attempts}): {exc}")
            time.sleep(2)
    raise RuntimeError("LocalStack tidak siap. Pastikan container LocalStack berjalan.")


def table_exists(table_name):
    client = dynamodb_client()
    try:
        client.describe_table(TableName=table_name)
        return True
    except ClientError as exc:
        if exc.response["Error"]["Code"] == "ResourceNotFoundException":
            return False
        raise


def create_table(table_name, partition_key):
    if table_exists(table_name):
        return

    client = dynamodb_client()
    client.create_table(
        TableName=table_name,
        KeySchema=[{"AttributeName": partition_key, "KeyType": "HASH"}],
        AttributeDefinitions=[{"AttributeName": partition_key, "AttributeType": "S"}],
        BillingMode="PAY_PER_REQUEST",
    )
    waiter = client.get_waiter("table_exists")
    waiter.wait(TableName=table_name)


def create_bucket():
    s3 = s3_client()
    try:
        s3.head_bucket(Bucket=S3_BUCKET_NAME)
    except ClientError:
        s3.create_bucket(Bucket=S3_BUCKET_NAME)


def create_queue():
    sqs = sqs_client()
    sqs.create_queue(QueueName=SQS_QUEUE_NAME)


def seed_admin_user():
    db = dynamodb_resource()
    table = db.Table(USERS_TABLE_NAME)
    existing = table.get_item(Key={"username": DEFAULT_ADMIN_USERNAME}).get("Item")
    if existing:
        return

    table.put_item(
        Item={
            "username": DEFAULT_ADMIN_USERNAME,
            "password_hash": generate_password_hash(DEFAULT_ADMIN_PASSWORD),
            "role": "admin",
            "created_at": int(time.time()),
        }
    )


def seed_menu():
    db = dynamodb_resource()
    table = db.Table(MENU_TABLE_NAME)
    existing = table.scan(Limit=1).get("Items", [])
    if existing:
        return

    menus = [
        {
            "menu_id": "menu-espresso-signature",
            "name": "Signature Velvet Latte",
            "category": "Latte",
            "description": "Espresso bold dengan steamed milk lembut, vanilla cream, dan caramel dust.",
            "price": Decimal("32000"),
            "emoji": "☕",
            "is_active": True,
            "created_at": int(time.time()),
        },
        {
            "menu_id": "menu-coldbrew-gold",
            "name": "Golden Cold Brew",
            "category": "Cold Brew",
            "description": "Cold brew 16 jam dengan brown sugar, citrus note, dan foam premium.",
            "price": Decimal("38000"),
            "emoji": "🧊",
            "is_active": True,
            "created_at": int(time.time()),
        },
        {
            "menu_id": "menu-mocha-royal",
            "name": "Royal Dark Mocha",
            "category": "Mocha",
            "description": "Dark chocolate, espresso, susu creamy, dan topping cocoa velvet.",
            "price": Decimal("42000"),
            "emoji": "🍫",
            "is_active": True,
            "created_at": int(time.time()),
        },
        {
            "menu_id": "menu-cappuccino-classic",
            "name": "Classic Cappuccino",
            "category": "Cappuccino",
            "description": "Espresso klasik dengan microfoam tebal dan aroma roasted beans.",
            "price": Decimal("30000"),
            "emoji": "🥛",
            "is_active": True,
            "created_at": int(time.time()),
        },
    ]

    with table.batch_writer() as batch:
        for item in menus:
            batch.put_item(Item=item)


def main():
    wait_for_localstack()
    create_table(MENU_TABLE_NAME, "menu_id")
    create_table(ORDERS_TABLE_NAME, "order_id")
    create_table(USERS_TABLE_NAME, "username")
    create_bucket()
    create_queue()
    seed_admin_user()
    seed_menu()

    print("Resource siap:")
    print(
        {
            "dynamodb_tables": [MENU_TABLE_NAME, ORDERS_TABLE_NAME, USERS_TABLE_NAME],
            "sqs_queue": SQS_QUEUE_NAME,
            "s3_bucket": S3_BUCKET_NAME,
            "admin_login": f"{DEFAULT_ADMIN_USERNAME} / {DEFAULT_ADMIN_PASSWORD}",
        }
    )


if __name__ == "__main__":
    main()
