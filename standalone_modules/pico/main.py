from config import *
from wifi import connect
from temp import run_protocol
from mqtt import ShedPiMQTTClient


# Where stuff happens
connect(WIFI_SSID, WIFI_PASSWORD, static_ip=WIFI_STATIC_IP, gateway_ip=WIFI_GATEWAY_IP, dns_ip=WIFI_DNS_SERVER_IP)

mqtt_client = None
try:
    mqtt_client = ShedPiMQTTClient(
        client_id=MQTT_CLIENT_ID,
        server=MQTT_SERVER,
        port=MQTT_PORT,
        username=MQTT_USERNAME,
        password=MQTT_PASSWORD,
        submission_topic=AM2320_SUBMISSION_TOPIC,
        discovery_topic=AM2320_DISCOVERY_TOPIC,
    )

    print("Running protocol")
    run_protocol(mqtt_client, discovery_payload)

finally:
    print("MQTT tearing down")
    if mqtt_client:
        mqtt_client.disconnect()

