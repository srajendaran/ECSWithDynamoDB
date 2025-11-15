import boto3
import os

TABLE_NAME = os.getenv("DYNAMODB_TABLE", "MyTable")

dynamodb = boto3.resource("dynamodb", region_name=os.getenv("AWS_REGION", "us-east-1"))
table = dynamodb.Table(TABLE_NAME)

def get_item_from_dynamo(item_id: str):
    response = table.get_item(Key={"id": item_id})
    return response.get("Item")
