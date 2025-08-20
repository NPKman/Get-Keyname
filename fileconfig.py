import os
from pathlib import Path

# Optional: load .env if you use python-dotenv and have .env locally
try:
    from dotenv import load_dotenv
    load_dotenv(dotenv_path=Path(__file__).with_name('.env'))
except Exception:
    pass

RABBITMQ_HOST = os.environ.get('RABBITMQ_HOST', '10.101.1.35')
RABBITMQ_PORT = int(os.environ.get('RABBITMQ_PORT', 5672))
RABBITMQ_USER = os.environ.get('RABBITMQ_USER', 'administrator')
RABBITMQ_PASS = os.environ.get('RABBITMQ_PASS', '')
EXCHANGE = os.environ.get('EXCHANGE', 'evmswss_command')

KEY_FILE = os.environ.get('KEY_FILE', 'key.txt')
CHARGER_IP = os.environ.get('CHARGER_IP', '10.120.2.225')
CHARGER_COMMAND = os.environ.get('CHARGER_COMMAND', 'get_config')