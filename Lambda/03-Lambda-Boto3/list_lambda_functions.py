import boto3

REGION = "ap-south-1"

lambda_client = boto3.client("lambda", region_name=REGION)

response = lambda_client.list_functions()

print("Lambda functions in", REGION)
print("--------------------------------")

if not response["Functions"]:
    print("No Lambda functions found.")
else:
    for function in response["Functions"]:
        print("Name:", function["FunctionName"])
        print("Runtime:", function.get("Runtime", "Not specified"))
        print("ARN:", function["FunctionArn"])
        print("--------------------------------")
