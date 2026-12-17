# Practical 3 – Manage AWS Lambda Using Python Boto3

## Objective

Use Python Boto3 to connect to AWS Lambda, list Lambda functions, and invoke a Lambda function.

## Prerequisites

- Python 3 installed.
- Boto3 installed (`python -m pip install boto3`).
- AWS credentials configured on your local computer, or an IAM role attached to the EC2 instance running the script.
- IAM permissions for `lambda:ListFunctions` and `lambda:InvokeFunction` on the intended function.

Do not place access keys directly in Python code. When running on EC2, use an instance profile / IAM role.

## Step 1 – Verify Boto3

```bash
python -m pip install boto3
python -c "import boto3; print(boto3.__version__)"
```

## Step 2 – List Lambda functions

Run:

```bash
python list_lambda_functions.py
```

The script calls `list_functions()` and prints each function's name, runtime, and ARN.

## Step 3 – Invoke a Lambda function

Update the function name in `invoke_lambda.py` if your function has a different name, then run:

```bash
python invoke_lambda.py
```

The script sends an empty JSON event `{}` to the Lambda function and prints the invocation status and returned payload.

## Step 4 – Run from an EC2 instance (optional)

1. Attach an IAM instance role to the EC2 instance.
2. Grant that role only the required Lambda permissions.
3. Install Python and Boto3 on EC2.
4. Copy the scripts to EC2.
5. Run the scripts from the EC2 terminal.

Do not copy your personal AWS access keys onto EC2.

## Example least-privilege policy idea

For one function, grant `lambda:InvokeFunction` only on that function's ARN, for example:

`arn:aws:lambda:ap-south-1:YOUR_ACCOUNT_ID:function:boto3-first-function`

For listing functions, `lambda:ListFunctions` generally requires `Resource: "*"`.

## Concepts learned

- Boto3 Lambda client
- `list_functions()`
- `invoke()`
- Synchronous invocation (`RequestResponse`)
- Reading the Lambda response payload
- Using IAM roles instead of embedded credentials

## Screenshot checklist

- `07-boto3-list-functions.png`
- `08-boto3-invoke-function.png`
- `09-cloudwatch-logs.png`
