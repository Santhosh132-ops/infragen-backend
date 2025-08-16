# InfraGen Backend ⚙️

Welcome to the backend repository for **InfraGen**! This is the engine room for our AI-powered tool that magically transforms plain English into production-ready Terraform code.

This project is a modern, serverless application built on AWS that uses the Google Gemini API as its core intelligence.

> **Note:** This repository contains only the backend Lambda function. The frontend code can be found in the `infragen-frontend` repository.

## ✨ Core Features

* **🤖 AI-Powered Code Generation:** Leverages the powerful Google Gemini 1.5 Flash model to understand complex user prompts and generate high-quality, best-practice Terraform code.

* **🚀 Fully Serverless:** Built entirely on AWS Lambda, which means it scales automatically to handle any load and you pay nothing when it's not in use.

* **🔒 Secure by Design:** Follows cloud security best practices by storing sensitive API keys in AWS Secrets Manager, completely separate from the application code.

* **🎯 Focused & Intelligent:** Includes a "guardrail" in the AI prompt to ensure it remains a specialized infrastructure tool, politely declining off-topic requests.

* **🌐 Web-Ready:** The API is exposed via Amazon API Gateway with CORS pre-configured, ready to be connected to any web frontend.

## 🛠️ Technology Stack

| Category | Technology | Purpose | 
 | ----- | ----- | ----- | 
| **Compute** | AWS Lambda (Python 3.13) | Serverless function execution | 
| **API Layer** | Amazon API Gateway | Manages and exposes the public API endpoint | 
| **AI Model** | Google Gemini 1.5 Flash | Natural language processing & code generation | 
| **Security** | AWS Secrets Manager | Secure storage of the Gemini API Key | 
| **Libs** | `boto3`, `google-generativeai` | AWS SDK and Google AI SDK for Python | 

## 🚀 Getting Started: Deployment Guide

Follow these steps to deploy your own instance of the InfraGen backend.

### Prerequisites

* ✅ An **AWS Account** with appropriate permissions.

* 🔑 A **Google Gemini API Key** from Google AI Studio.

* 🐍 **Python 3.11+** installed on your local machine.

* 🐳 **Docker Desktop** installed and running.

### Deployment Steps

1. **Secure Your API Key**

   * Navigate to **AWS Secrets Manager**.

   * Store your Google Gemini API key as a new secret with the name `GeminiAPIKey`.

2. **Build Local Dependencies**

   * This is a crucial step to ensure your Python libraries are compatible with the Lambda Linux environment. Run this command from the project's root directory:

   ```
   docker run --platform linux/amd64 --rm --entrypoint /bin/sh -v "$(pwd)":/var/task public.ecr.aws/lambda/python:3.13 -c "pip install -r requirements.txt -t ./packages && chmod -R 755 ./packages"
   
   ```

3. **Create the Deployment Package**

   * This command bundles your application code and the dependencies into a single `.zip` file ready for upload.

   ```
   zip -r lambda_final.zip app.py packages/
   
   ```

4. **Deploy the Lambda Function**

   * In the AWS Console, create a new **Lambda function** using the Python 3.13 runtime.

   * **Permissions:** Edit its IAM Role and attach a policy that allows the `secretsmanager:GetSecretValue` action.

   * **Environment Variable:** Set a variable with the Key `SECRET_NAME` and the Value `GeminiAPIKey`.

   * **Handler:** Change the handler to `app.lambda_handler`.

   * **Upload:** Upload the `lambda_final.zip` package you just created.

5. **Expose the API**

   * In **Amazon API Gateway**, create a new HTTP API.

   * Create a **`POST`** route on the `/generate` path.

   * Set the integration target for this route to your newly created Lambda function.

   * Under the **CORS** settings for the API, configure it to allow `POST` and `OPTIONS` requests from your frontend's domain (or `*` for public access).
