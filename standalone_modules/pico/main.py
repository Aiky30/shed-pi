from wifi import connect
from temp import run_protocol
from mqtt import connect as mqtt_connect

# Configuration
WIFI_SSID = '**********'
WIFI_PASSWORD = '*********'
WIFI_STATIC_IP = '192.168.1.2'
WIFI_GATEWAY_IP = '192.168.1.254'

MQTT_USERNAME: str = "homeassistant"
MQTT_PASSWORD: str ="*********"
MQTT_PORT: int = 1883
MQTT_CLIENT_ID: str = ""
MQTT_SERVER: str = "core-mosquitto"

# Where stuff happens
connect(WIFI_SSID, WIFI_PASSWORD, static_ip=WIFI_STATIC_IP, gateway_ip=WIFI_GATEWAY_IP)

mqtt_connect(
    client_id=MQTT_CLIENT_ID,
    server=MQTT_SERVER,
    port=MQTT_PORT,
    username=MQTT_USERNAME,
    password=MQTT_PASSWORD,
)

run_protocol()

