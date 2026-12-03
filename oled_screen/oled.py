from luma.core.interface.serial import i2c
from luma.core.render import canvas
from luma.oled.device import ssd1306
from time import sleep

def display_message(device_address, message: str, coor: tuple):
    serial = i2c(port=1, address=device_address)

    device = ssd1306(serial, rotate=0)

    with canvas(device) as draw:
        draw.rectangle(device.bounding_box, outline="white", fill="black")
        draw.text(coor, message, fill="white")
    sleep(10)

def main():
    display_message()
    
if __name__ == "__main__":
    main()