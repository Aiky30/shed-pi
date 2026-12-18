"""
AM2320 pinout

Device   | Pin 1 (3.3v)  | Pin 2 (SDA) | Pin 3 (gnd) | Pin 4 (SCL)
------------------------------------------------------------------
RPI 5    | Pin 1 (3.3v)  | Pin 3 (SDA) | Pin 6 (gnd) | Pin 5 (SCL)
Pico WH  | Pin 36 (3.3v) | Pin 1 (SDA) | Pin 3 (gnd) | Pin 2 (SCL)
"""
import time
from machine import I2C, Pin

import am2320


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
    def __init__(self):
        super().__init__()

        i2c: I2C = I2C(0, scl=Pin(1), sda=Pin(0), freq=50000)  # freq=100000
        self.component = am2320.AM2320(i2c)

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

    def start(self, run_for: float = 2):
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

        print("temp: ", self.component.temperature())
        print("humidity: ", self.component.humidity())


def run_protocol():
    device = DeviceProtocol()

    try:
        device.start()
    finally:
        device.shutdown()


if __name__ == "__main__":
    run_protocol()

