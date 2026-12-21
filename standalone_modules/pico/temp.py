"""
AM2320 pinout

Device   | Pin 1 (3.3v)  | Pin 2 (SDA) | Pin 3 (gnd) | Pin 4 (SCL)
------------------------------------------------------------------
RPI 5    | Pin 1 (3.3v)  | Pin 3 (SDA) | Pin 6 (gnd) | Pin 5 (SCL)
Pico WH  | Pin 36 (3.3v) | Pin 1 (SDA) | Pin 3 (gnd) | Pin 2 (SCL)
"""
import time
from machine import I2C, Pin

from am2320 import AM2320


class BaseProtocol:
    def __init__(self): ...

    def start(self) -> None:
        """
        Start any services or logic on demand
        """
        ...

    def stop(self) -> None:
        """
        Stop any services or logic on demand
        """
        ...

    def startup(self) -> None:
        """
        Run at startup
        """
        ...

    def shutdown(self) -> None:
        """
        Run at destruction
        """
        ...

    def run(self) -> None:
        """
        @deprecated("Deprecated run method is replaced by start")
        """
        raise NotImplementedError


# @dataclass
# class DataReading:
#    temperature: float
#     humidity: float

#     def serialize(self) -> dict:
#         return {"temperature": self.temperature, "humidity": self.humidity}


class DeviceProtocol(BaseProtocol):
    def __init__(self, mqtt_client, discovery_payload):
        super().__init__()

        self.mqtt_client = mqtt_client
        print("Connecting MQTT client")
        mqtt_client.connect()
        print("Submitting discovery payload")
        mqtt_client.submit_discovery_payload(discovery_payload)
        mqtt_client.disconnect()

        i2c: I2C = I2C(0, scl=Pin(1), sda=Pin(0), freq=50000)  # freq=100000
        self.component = AM2320(i2c)

        self.scan_for_component(i2c)

        self.should_stop = False

    def scan_for_component(self, i2c):
        print("Scanning i2c")
        devices = None
        while not devices:
            devices = i2c.scan()
            print("Devices found: ", len(devices))
            for d in devices:
                print(hex(d))

    def stop(self):
        print("Stopping device protocol")

        self.should_stop = True

    def start(self, run_for: float = 60):
        """
        :param run_for: Time to wait between reads
        """
        print("Starting device protocol")

        while not self.should_stop:
            self.read_data()
            time.sleep(run_for)

    def shutdown(self) -> None:
        self.stop()

    def run(self): ...

    def read_data(self):
        print("Reading component ")
        self.component.measure()

        # reading: DataReading = DataReading(
        #    temperature=self.component.temperature(),
        #     humidity=self.component.humidity(),
        # )
        print("temperature", self.component.temperature(), "humidity", self.component.humidity())
        print("Submitting discovery payload")
        self.mqtt_client.connect()
        # TODO: Validate that the values are as expected before submitting
        self.mqtt_client.submit_reading({
            "temperature": self.component.temperature(),
            "humidity": self.component.humidity()
        })
        self.mqtt_client.disconnect()


def run_protocol(client, discovery_payload):
    device = DeviceProtocol(client, discovery_payload)

    try:
        device.start()
    finally:
        device.shutdown()


