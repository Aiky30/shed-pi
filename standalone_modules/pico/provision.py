from wifi import wlan, connect


if __name__ == "__main__":
    # Provisioning script
    from config import WIFI_SSID, WIFI_PASSWORD, WIFI_STATIC_IP, WIFI_GATEWAY_IP, WIFI_DNS_SERVER_IP

    try: 
        wlan = connect(WIFI_SSID, WIFI_PASSWORD, static_ip=WIFI_STATIC_IP, gateway_ip=WIFI_GATEWAY_IP, dns_ip=WIFI_DNS_SERVER_IP)
        
        import mip

        mip.install("umqtt.simple")
        mip.install("github:mcauser/micropython-am2320")

    finally:
        print("Disconnecting")
        wlan.disconnect()
    

