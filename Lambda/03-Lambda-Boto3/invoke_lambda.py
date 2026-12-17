import json
import boto3

REGION = "ap-south-1"
FUNCTION_NAME = "boto3-first-function"

lambda_client = boto3.client("lambda", region_name=REGION)

response = lambda_client.invoke(
    FunctionName=FUNCTION_NAME,
    InvocationType="RequestResponse",
    Payload=json.dumps({}).encode("utf-8")
)

payload = response["Payload"].read().decode("utf-8")

print("Lambda invocation completed.")
print("HTTP status:", response["StatusCode"])
print("Function error:", response.get("FunctionError", "None"))
print("Lambda response:", payload)
