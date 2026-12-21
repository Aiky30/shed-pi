# Configuration
WIFI_SSID = '******'
WIFI_PASSWORD = '******'
WIFI_STATIC_IP = '192.168.1.31'
WIFI_GATEWAY_IP = '192.168.1.254'

MQTT_USERNAME: str = "homeassistant"
MQTT_PASSWORD: str ="******"
MQTT_PORT: int = 1883
MQTT_CLIENT_ID: str = "123456789"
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
