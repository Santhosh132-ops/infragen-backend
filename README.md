InfraGen Backend ⚙️
This repository contains the serverless backend for InfraGen, an AI-powered tool that converts natural language descriptions into production-ready Terraform code.

This backend is built on AWS Lambda and uses the Google Gemini API to power its code generation capabilities.

Features
Serverless Architecture: Built entirely on AWS Lambda, ensuring infinite scalability and zero idle costs.

AI-Powered Code Generation: Leverages the Google Gemini 1.5 Flash model to understand user prompts and generate high-quality Terraform code.

Secure by Design: API keys are securely stored using AWS Secrets Manager and are never hardcoded.

Focused Logic: Includes a "guardrail" to ensure the AI only responds to requests related to cloud infrastructure.

CORS Enabled: The API is configured via Amazon API Gateway to allow requests from the web frontend.

Tech Stack
Compute: AWS Lambda (Python 3.13 Runtime)

API: Amazon API Gateway (HTTP API)

AI Model: Google Gemini 1.5 Flash API

Security: AWS Secrets Manager

Dependencies: boto3, google-generativeai

Setup and Deployment
Prerequisites
An AWS Account

A Google Gemini API Key

Python 3.11+ installed locally

Docker Desktop installed locally

Deployment Steps
Store API Key: Store your Google Gemini API key in AWS Secrets Manager with the secret name GeminiAPIKey.

Build Dependencies: Run the following Docker command in the project root to build the Python packages for the correct Linux environment:

docker run --platform linux/amd64 --rm --entrypoint /bin/sh -v "$(pwd)":/var/task public.ecr.aws/lambda/python:3.13 -c "pip install -r requirements.txt -t ./packages && chmod -R 755 ./packages"

Create Deployment Package: Create a .zip file containing the app.py script and the packages/ directory.

zip -r lambda_final.zip app.py packages/

Deploy to Lambda:

Create a new Python 3.13 Lambda function in the AWS Console.

Attach a policy to its IAM role that allows secretsmanager:GetSecretValue.

Set an environment variable SECRET_NAME to GeminiAPIKey.

Set the handler to app.lambda_handler.

Upload the lambda_final.zip package.

Create API Gateway Endpoint:

Create a new HTTP API in Amazon API Gateway.

Create a POST route at /generate that integrates with your Lambda function.

Configure CORS to allow requests from your frontend's domain.
