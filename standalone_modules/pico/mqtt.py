from umqtt.simple import MQTTClient


def connect(client_id, server, port, username, password):
    client = MQTTClient(
        client_id=client_id,
        server=server,
        port=port,
        user=username,
        password=password,
    )
