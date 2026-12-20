import ujson

from umqtt.simple import MQTTClient


def connect(client_id, server, port, username, password):
    client = MQTTClient(
        client_id=client_id,
        server=server,
        port=port,
        user=username,
        password=password,
    )
    client.connect()
    return client

def disconnect(client):
    client.disconnect()

def submit_discovery_payload(topic, payload):
    client.publish(discovery_topic, ujson.dumps(payload).encode('utf-8'), retain=True)

def submit_reading(topic, payload):
    client.publish(topic, ujson.dumps(payload).encode('utf-8'))
