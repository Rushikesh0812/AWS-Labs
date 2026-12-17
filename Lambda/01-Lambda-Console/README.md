# Practical 1 – Manage AWS Lambda Using the AWS Management Console

## Objective

Create and test a Lambda function using the AWS Management Console.

## Steps

1. Sign in to the AWS Management Console.
2. Set the region to `Asia Pacific (Mumbai) – ap-south-1`.
3. Search for **Lambda** and open the Lambda service.
4. Select **Create function**.
5. Choose **Author from scratch**.
6. Function name: `boto3-first-function` (or another unique name).
7. Runtime: choose a currently supported Python runtime, for example Python 3.12 if available.
8. For permissions, create or select an execution role with basic Lambda logging permissions (`AWSLambdaBasicExecutionRole`).
9. Create the function.
10. In the Code tab, replace the sample code with:

```python
import json

def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Hello from AWS Lambda!",
            "status": "Success",
            "service": "Lambda Practical"
        })
    }
```

11. Select **Deploy** to publish the code.
12. Select **Test**, create a test event named `test-event` with `{}` as the event JSON, and save it.
13. Select **Test** again.
14. Review the execution result and returned response.
15. Open **Monitor** → **View CloudWatch logs** to inspect the execution log stream.

## Expected result

The function should return a successful response containing the message `Hello from AWS Lambda!`, with status `Success`.

## Concepts learned

- Lambda function creation
- Runtime and execution role
- Handler function (`lambda_handler`)
- Test events and invocation
- CloudWatch execution logs

## Screenshot checklist

Save screenshots in the repository's `screenshots/` folder:

- `01-console-create-function.png`
- `02-console-function-code.png`
- `03-console-test-success.png`
- `09-cloudwatch-logs.png`

Capture the actual console result from your account. Do not include credentials or sensitive account information.
