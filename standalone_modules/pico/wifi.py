import network
from time import sleep

wlan = network.WLAN(network.STA_IF)


def connect(
    ssid: str,
    password: str,
    static_ip: Optional[str] = None,
    subnet_mask: str = '255.255.255.0',
    gateway_ip: Optional[str] = None,
    dns_ip: str = '8.8.8.8',
    ):
    
    # Init Wi-Fi Interface
    wlan.active(True)

    # Connect to the network
    wlan.connect(ssid, password)

    # Wait for Wi-Fi connection
    connection_timeout = 30
    while connection_timeout > 0:
        # Checking wlan.status() ensures both Wi-Fi association and DHCP IP assignment succeeded.
        if wlan.status() == 3:
            break
        connection_timeout -= 1
        print('Waiting for Wi-Fi connection...')
        sleep(1)
    
    # Set static IP address
    wlan.ifconfig()
    # wlan.ifconfig((static_ip, subnet_mask, gateway_ip, dns_ip))

    # Check if connection is successful
    if wlan.status() != 3:
        raise RuntimeError('Failed to connect')
    else:
        print('Connection successful!')
    
        print("Config:", wlan.ifconfig())
        import socket
        print("Resolved:", socket.getaddrinfo("example.com", 80)[0][-1])

    
    return wlan


if __name__ == "__main__":

    from config import WIFI_SSID, WIFI_PASSWORD, WIFI_STATIC_IP, WIFI_GATEWAY_IP, WIFI_DNS_SERVER_IP

    try: 
        wlan = connect(WIFI_SSID, WIFI_PASSWORD, static_ip=WIFI_STATIC_IP, gateway_ip=WIFI_GATEWAY_IP, dns_ip=WIFI_DNS_SERVER_IP)
        
        # DNS test
        import socket
        print("Resolved:", socket.getaddrinfo("example.com", 80)[0][-1])
    finally:
        print("Disconnecting")
        wlan.disconnect()
    

