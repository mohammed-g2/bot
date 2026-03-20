import os
import secrets
import logging
from dotenv import load_dotenv

base_dir = os.path.abspath(os.path.dirname(__file__))
data_dir = os.path.join(base_dir, 'data')


def configure():
  load_dotenv(os.path.join(base_dir, '.env'))
  os.makedirs(data_dir, exist_ok=True)  
  logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", 
    level=logging.ERROR)
  
  return {
    'TOKEN': os.environ.get('TOKEN'),
    'CHANNEL_ID': os.environ.get('CHANNEL_ID'),
    'SECRET_KEY': secrets.token_hex(16)
  }
