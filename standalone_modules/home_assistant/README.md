# Home assistant

## Installation

Install via Rasberry pi Imager and flash a sd card

## Configuration

Configure wifi with the command:
```
ha network update wlan0 --ipv4-method auto --wifi-auth wpa-psk --wifi-ssid 'ssid' MISSING PSK, and one other option I think 
```

Note: The ssid and password need to be correct for the command to work, it tries to connect when saving and won't save if the wifi is not active and in range. 

Visit: http://homeassistant/

Connection docs: https://www.home-assistant.io/installation/raspberrypi/#access-home-assistant

## MQTT Broker 

Docs: https://www.home-assistant.io/integrations/mqtt/

Settings -> Devices and Services -> Add integration -> MQTT


