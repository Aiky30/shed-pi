from machine import ADC
import time

sensor = ADC(4)
conversion_factor = 3.3 / 65535

while True:
    reading = sensor.read_u16() * conversion_factor
    temp_c = 27 - (reading - 0.706) / 0.001721
    temp_f = temp_c * 9 / 5 + 32
    print(f"{temp_c:.1f} °C / {temp_f:.1f} °F")
    time.sleep(2)
