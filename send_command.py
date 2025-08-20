import json
import pika
import fileconfig as cfg


def main():
    # Read keys from key.txt, ignoring blank lines
    with open(cfg.KEY_FILE, 'r', encoding='utf-8') as f:
        keys = [line.strip() for line in f if line.strip()]

    credentials = pika.PlainCredentials(cfg.RABBITMQ_USER, cfg.RABBITMQ_PASS)
    connection_params = pika.ConnectionParameters(host=cfg.RABBITMQ_HOST,
                                                  port=cfg.RABBITMQ_PORT,
                                                  credentials=credentials)

    connection = pika.BlockingConnection(connection_params)
    channel = connection.channel()

    for key in keys:
        payload = {
            "charger": {
                "ipaddress": cfg.CHARGER_IP,
                "command": cfg.CHARGER_COMMAND,
                "key_name": key
            }
        }
        channel.basic_publish(exchange=cfg.EXCHANGE, routing_key='', body=json.dumps(payload))
        print(f"Sent command for key: {key}")

    connection.close()


if __name__ == '__main__':
    main()