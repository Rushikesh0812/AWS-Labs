# AWS Lambda – Three Methods of Working with Lambda

This repository contains three practicals demonstrating how to create, test, invoke, inspect, and manage an AWS Lambda function using three methods:

1. AWS Management Console
2. AWS Command Line Interface (AWS CLI)
3. Python Boto3 SDK

**AWS Region used in the lab:** `ap-south-1` (Mumbai)  
**Example function name:** `boto3-first-function`  
**Runtime example:** Python 3.12 (choose a currently supported runtime in your AWS account).

## Repository structure

```text
AWS-Lambda-Three-Methods/
├── README.md
├── 01-Lambda-Console/
│   └── README.md
├── 02-Lambda-AWS-CLI/
│   ├── README.md
│   └── lambda_function.py
├── 03-Lambda-Boto3/
│   ├── README.md
│   ├── list_lambda_functions.py
│   └── invoke_lambda.py
└── screenshots/
```

## Practical 1 – AWS Management Console

Create a Lambda function in the AWS Console, add a test event, deploy the code, run the test, and review its execution result and CloudWatch logs.

## Practical 2 – AWS CLI

Use terminal commands to create a deployment ZIP, create a Lambda function, invoke it, inspect its configuration, update its code, and delete it when cleanup is required.

## Practical 3 – Python Boto3

Use Python scripts to list Lambda functions and invoke a Lambda function programmatically. Run the scripts from a computer with configured AWS credentials or from an EC2 instance with an appropriate IAM instance role.

## Lambda function code used in these labs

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

## IAM permissions

Use least privilege. The identity performing the operations needs permissions appropriate to the actions, for example:

- Console / CLI / Boto3 management: `lambda:CreateFunction`, `lambda:GetFunction`, `lambda:ListFunctions`, `lambda:UpdateFunctionCode`, `lambda:DeleteFunction`
- Invocation: `lambda:InvokeFunction`
- Passing an execution role during creation: `iam:PassRole`
- Lambda execution role: permissions needed by the function itself; for basic CloudWatch logging, attach `AWSLambdaBasicExecutionRole`.

Do not use broad administrator permissions for routine workloads. Restrict resources to the specific function ARN wherever possible.

## Security notes

- Never upload AWS access keys, secret keys, session tokens, credential CSV files, or your `.aws` folder to GitHub.
- Prefer IAM roles for workloads running on EC2.
- Do not put credentials inside Python source files.
- Review AWS costs and delete lab resources when no longer needed.

## GitHub upload steps

1. Sign in to GitHub and select **New repository**.
2. Repository name: `AWS-Lambda-Three-Methods`.
3. Add a description such as `AWS Lambda practicals using Console, AWS CLI and Python Boto3`.
4. Choose Public or Private according to your preference.
5. Create the repository.
6. On your computer, extract this project ZIP.
7. Open the extracted folder in File Explorer.
8. Open a terminal in that folder and run:

```bash
git init
git add .
git commit -m "Add AWS Lambda practicals using three methods"
git branch -M main
git remote add origin https://github.com/YOUR-GITHUB-USERNAME/AWS-Lambda-Three-Methods.git
git push -u origin main
```

Replace `YOUR-GITHUB-USERNAME` with your GitHub username. If Git asks you to authenticate, use GitHub's supported sign-in flow or a personal access token; never store a token in the repository.

## Screenshot naming plan

Save your own screenshots in the root `screenshots/` folder using names such as:

- `01-console-create-function.png`
- `02-console-function-code.png`
- `03-console-test-success.png`
- `04-cli-create-function.png`
- `05-cli-invoke-function.png`
- `06-cli-function-details.png`
- `07-boto3-list-functions.png`
- `08-boto3-invoke-function.png`
- `09-cloudwatch-logs.png`

Only add screenshots after performing the matching step. Remove or redact account IDs, access keys, secret keys, and other sensitive information before publishing.
