import network
from time import sleep


def connect(
    ssid: str,
    password: str,
    static_ip: Optional[str] = None,
    subnet_mask: str = '255.255.255.0',
    gateway_ip: Optional[str] = None,
    dns_server: str = '8.8.8.8',
    ):
    
    # Init Wi-Fi Interface
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    # Connect to the network
    wlan.connect(ssid, password)

    # Wait for Wi-Fi connection
    connection_timeout = 10
    while connection_timeout > 0:
        if wlan.status() >= 3:
            break
        connection_timeout -= 1
        print('Waiting for Wi-Fi connection...')
        sleep(1)

    # Set static IP address
    wlan.ifconfig((static_ip, subnet_mask, gateway_ip, dns_server))

    # Check if connection is successful
    if wlan.status() != 3:
        raise RuntimeError('Failed to connect')
    else:
        print('Connection successful!')
        network_info = wlan.ifconfig()
        print('IP address:', network_info[0])

