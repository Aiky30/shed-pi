import ujson

from umqtt.simple import MQTTClient


class ShedPiMQTTClient:
    def __init__(
        self,
        client_id="",
        server="",
        port=0,
        username="",
        password="",
        submission_topic="",
        discovery_topic=""
    ):
        
        self.client_id=client_id
        self.server=server
        self.port=port
        self.username=username
        self.password=password
        self.submission_topic = submission_topic
        self.discovery_topic = discovery_topic
        self.client = None
        
    def connect(self):
        self.client = MQTTClient(
            client_id=self.client_id,
            server=self.server,
            port=self.port,
            user=self.username,
            password=self.password,
            keepalive=0,
        )
        self.client.connect()
        print("connected MQTT client")

    def disconnect(self):
        if self.client:
            self.client.disconnect()
        self.client = None

    def submit_discovery_payload(self, payload):
        self.client.publish(self.discovery_topic, ujson.dumps(payload).encode('utf-8'), retain=True)

    def submit_reading(self, payload):
        self.client.publish(self.submission_topic, ujson.dumps(payload).encode('utf-8'), retain=True)

