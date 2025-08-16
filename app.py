import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'packages'))
import json
import boto3
import os
import google.generativeai as genai



# Get the secret name from an environment variable for security
SECRET_NAME = os.environ['SECRET_NAME']

# This function fetches the API key from AWS Secrets Manager
def get_gemini_api_key():
    """Fetches the Gemini API key from AWS Secrets Manager."""
    session = boto3.session.Session()
    client = session.client(service_name='secretsmanager')
    
    try:
        get_secret_value_response = client.get_secret_value(SecretId=SECRET_NAME)
        secret = json.loads(get_secret_value_response['SecretString'])
        return secret['GEMINI_API_KEY']
    except Exception as e:
        print(f"Error retrieving secret: {e}")
        raise e

# This is the main entry point for the Lambda function
def lambda_handler(event, context):
    """
    Main Lambda handler function.
    Takes a user prompt, gets a Terraform script from Gemini, and returns it.
    """
    print(f"Received event: {event}")

    try:
        # 1. Get the Gemini API Key securely
        api_key = get_gemini_api_key()
        genai.configure(api_key=api_key)

        # 2. Extract the user's prompt from the incoming request body
        body = json.loads(event.get('body', '{}'))
        user_prompt = body.get('prompt')

        if not user_prompt:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
                'body': json.dumps({'error': 'Prompt is missing from the request body.'})
            }
            
        # 3. *** UPDATED PROMPT ENGINEERING ***
        full_prompt = f"""
        You are an expert AWS and DevOps engineer specializing in Terraform. Your task is to convert a user's natural language request into a high-quality, production-ready Terraform HCL script.

        RULES:
        - First, analyze the user's request.
        - If the request is NOT about creating cloud infrastructure, Terraform, AWS, GCP, or Azure, then your ONLY response must be the exact phrase: "I am an infrastructure assistant and cannot help with that."
        - If the request IS about cloud infrastructure, then your ONLY response must be valid Terraform HCL code.
        - Do not include any other explanations, introductions, or concluding remarks in your response.
        - Do not wrap the code in markdown backticks (```hcl ... ```).
        - Use the AWS provider version ~> 5.0.

        User's Request:
        "{user_prompt}"
        """

        # 4. Call the Gemini API
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(full_prompt)
        
        generated_text = response.text.strip()
        
        # 5. *** NEW LOGIC TO CHECK RESPONSE TYPE ***
        is_rejection = "I am an infrastructure assistant" in generated_text

        # 6. Return the successful response with a type indicator
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'isCode': not is_rejection,
                'content': generated_text
            })
        }

    except Exception as e:
        print(f"An error occurred: {e}")
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': 'An internal error occurred.'})
        }
