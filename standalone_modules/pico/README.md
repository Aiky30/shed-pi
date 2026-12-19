# Raspberry Pi Pico

## Provisioning 

First install the firmware for Micropython

Connect the Raspberry Pi Pico to your computer while holding the BOOTSEL button at the same time. This puts the pico into bootloader mode to flash the firmware.

Follow the following instructions where Thonny is used to add the Micropython firmware and a connection to the pico: https://randomnerdtutorials.com/getting-started-raspberry-pi-pico-w/#install-thonny-ide

if you get "Unable to connect to /dev/ttyACM0: [Errno 13] could not open port /dev/ttyACM0: [Errno 13] Permission denied: '/dev/ttyACM0'"
Add the user to the dialout group 
```
sudo usermod -a -G dialout joebloggs
```

## Pico Pinout

https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#layout_wireless

## Install libraries

Use the Thonny view->files option to copy and paste

Or use mip, by first connecting by wifi and then
```
import mip
mip.install("github:mcauser/micropython-am2320")
```

## UQMTT
https://mpython.readthedocs.io/en/v2.2.1/library/mPython/umqtt.simple.html?googsrc=ai-uk

