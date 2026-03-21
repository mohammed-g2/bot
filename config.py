import os
import secrets
from datetime import datetime, timezone, timedelta
import jwt
from dotenv import load_dotenv

base_dir = os.path.abspath(os.path.dirname(__file__))
data_dir = os.path.join(base_dir, 'data')


def configure():
  load_dotenv(os.path.join(base_dir, '.env'))
  
  if not os.path.isdir(data_dir):
    os.makedirs(data_dir, exist_ok=True)
  
  if os.environ.get('ENV') == 'development':
    import logging
    logging.basicConfig(
      format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", 
      level=logging.ERROR)
  
  return {
    'TOKEN': os.environ.get('TOKEN'),
    'CODE': os.environ.get('CODE'),
    'CHANNEL_ID': os.environ.get('CHANNEL_ID'),
    'SECRET_KEY': os.environ.get('SECRET_KEY') or secrets.token_hex(16),
    'ALLOWED_EXTENSIONS': ['xml'],
    'UPLOAD_FOLDER': data_dir,
    'MAX_CONTENT_LENGTH': 2 * 1024 * 1024
  }


def allowed_file(filename: str, allowed_ext: list):
  return\
    '.' in filename and\
    filename.rsplit('.', 1)[1].lower() in allowed_ext


def generate_timed_token(secret_key: str, payload: dict) -> str:
  now = datetime.now(timezone.utc)
  payload.update({
    'exp': now + timedelta(hours=1),
    'iat': now,
    'nbf': now
  })
  return jwt.encode(payload, secret_key, algorithm='HS256')


def decode_timed_token(secret_key: str, token: str) -> str:
  decoded = jwt.decode(token, secret_key, algorithms=['HS256'])
  if decoded['task'] != 'file-upload':
    raise ValueError('Invalid Token')
