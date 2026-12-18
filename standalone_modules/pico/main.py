from wifi import connect
from temp import run_protocol

ssid = '**********'
password = '*********'
static_ip = '192.168.1.2'
gateway_ip = '192.168.1.254'

connect(ssid, password, static_ip=static_ip, gateway_ip=gateway_ip)

run_protocol()

