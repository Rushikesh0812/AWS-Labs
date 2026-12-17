# Practical 2 – Manage AWS Lambda Using AWS CLI

## Objective

Use AWS CLI to package, create, invoke, inspect, update, and optionally delete a Lambda function.

## Prerequisites

- AWS CLI v2 installed and configured.
- Region set to `ap-south-1`.
- An IAM identity with the required Lambda permissions.
- An existing Lambda execution role ARN. The role must trust `lambda.amazonaws.com` and should have `AWSLambdaBasicExecutionRole` for CloudWatch logs.

Check the CLI and identity:

```bash
aws --version
aws sts get-caller-identity
aws configure get region
```

If needed, set the region:

```bash
aws configure set region ap-south-1
```

## Step 1 – Create the function code

Use the `lambda_function.py` file in this folder. The handler name is `lambda_function.lambda_handler`.

## Step 2 – Package the code

On Windows PowerShell, from this practical folder:

```powershell
Compress-Archive -Path .\lambda_function.py -DestinationPath .\function.zip -Force
```

## Step 3 – Create the Lambda function

Replace the example role ARN with your actual Lambda execution role ARN:

```bash
aws lambda create-function --region ap-south-1 --function-name lambda-cli-practical --runtime python3.12 --role arn:aws:iam::YOUR_ACCOUNT_ID:role/YOUR_LAMBDA_EXECUTION_ROLE --handler lambda_function.lambda_handler --zip-file fileb://function.zip
```

Use a runtime currently supported in your account. The role ARN must be real; do not copy the placeholder.

## Step 4 – Wait until the function is active

```bash
aws lambda wait function-active-v2 --region ap-south-1 --function-name lambda-cli-practical
```

## Step 5 – Invoke the function

PowerShell:

```powershell
aws lambda invoke --region ap-south-1 --function-name lambda-cli-practical --payload '{}' --cli-binary-format raw-in-base64-out response.json
Get-Content .\response.json
```

The command writes the function response to `response.json`. A successful synchronous invocation normally reports HTTP status code `200`; also inspect the response payload.

## Step 6 – View function configuration

```bash
aws lambda get-function-configuration --region ap-south-1 --function-name lambda-cli-practical --output table
```

## Step 7 – Update function code (optional)

After changing `lambda_function.py`, rebuild `function.zip`, then run:

```bash
aws lambda update-function-code --region ap-south-1 --function-name lambda-cli-practical --zip-file fileb://function.zip
```

## Step 8 – Delete the lab function (cleanup)

Only after you have finished testing and saved your evidence:

```bash
aws lambda delete-function --region ap-south-1 --function-name lambda-cli-practical
```

## Expected result

The CLI creates the function, invokes it, and saves the returned JSON response in `response.json`.

## Concepts learned

- Lambda deployment ZIP
- `create-function`
- `invoke`
- `get-function-configuration`
- `update-function-code`
- `delete-function`

## Screenshot checklist

- `04-cli-create-function.png`
- `05-cli-invoke-function.png`
- `06-cli-function-details.png`

Do not publish your credentials, role secrets, or unredacted account details.
