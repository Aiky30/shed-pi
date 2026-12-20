from wifi import connect
from temp import run_protocol
from mqtt import (
  connect as mqtt_connect,
  disconnect as mqtt_disconnect,
  submit_discovery_payload,
)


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

submission_topic = b"homeassistant/sensor/garage_temp/state"
discovery_topic = b"homeassistant/sensor/garage_temp/config"
discovery_payload = {
  "dev": {
    "ids": "ffffffffffffff",
    "name": "Garage",
    "mf": "Unknown",
    "mdl": "am2320",
    "sw": "1.0",
    "sn": "ffffffffffffff",
    "hw": "1.0"
  },
  "o": {
    "name":"am2320mqtt",
    "sw": "2.1",
    "url": "https://am2320mqtt.example.com/support"
  },
  "cmps": {
    "garage_temp_sensor_id1": {
      "p": "sensor",
      "device_class":"temperature",
      "unit_of_measurement":"°C",
      "value_template":"{{ value_json.temperature}}",
      "unique_id":"temp01ae_t"
    },
    "garage_humidity_sensor_id1": {
      "p": "sensor",
      "device_class":"humidity",
      "unit_of_measurement":"%",
      "value_template":"{{ value_json.humidity}}",
      "unique_id":"temp01ae_h"
    }
  },
  "state_topic":"homeassistant/sensor/garage_temp/state",
  "qos": 2
}


# Where stuff happens
connect(WIFI_SSID, WIFI_PASSWORD, static_ip=WIFI_STATIC_IP, gateway_ip=WIFI_GATEWAY_IP)

try:
  mqtt_client = mqtt_connect(
      client_id=MQTT_CLIENT_ID,
      server=MQTT_SERVER,
      port=MQTT_PORT,
      username=MQTT_USERNAME,
      password=MQTT_PASSWORD,
  )
  run_protocol(mqtt_client, discovery_payload, submission_topic)

finally:
  mqtt_disconnect(mqtt_client)
