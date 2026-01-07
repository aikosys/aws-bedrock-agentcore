import random
import string
import boto3

def generate_password(length=8):
    chars = random.choice(string.ascii_lowercase) + random.choice(string.ascii_uppercase) + random.choice(string.digits)
    chars += ''.join(random.choices(string.ascii_letters + string.digits, k=length-3))
    return ''.join(random.sample(chars, len(chars)))


def create_user(user_pool_id, username, password):
    boto_session = boto3.Session()
    region = boto_session.region_name
    
    # Initialize Cognito client
    cognito_client = boto3.client("cognito-idp", region_name=region)
    # Create User
    cognito_client.admin_create_user(
        UserPoolId=user_pool_id,
        Username=username,
        TemporaryPassword="Temp123!",
        MessageAction="SUPPRESS",
    )

    # Set Permanent Password
    cognito_client.admin_set_user_password(
        UserPoolId=user_pool_id,
        Username=username,
        Password=password,
        Permanent=True,
    )