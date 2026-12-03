from oled_screen.oled import display_message
from gpiozero import Servo
#from servo.servo import rotate_clockwise, rotate_counterclockwise, feeder_servo
from servo.servo import feeder_servo_forward, feeder_servo_backward
#from servo.servo import feeder_servo
from pn532.pn532 import program
#from ultrasonic_sensor.ultrasonic import
from time import sleep
from servo.servo import open_door, close_door, door_servo

oled_address = 0x3c
center_coor = (30, 20)
message = "Hello"
#display_message(oled_address, message, center_coor)

def feed_pet():
    feeder_servo_forward(0.25)
    sleep(0.5)
    feeder_servo_backward(0.29)

def main():
    #display_message(oled_address, message, center_coor)
    #rotate_clockwise(1)

    open_door(0.5)
    sleep(3)
    target_angle = door_servo.value
    sleep(0.25)
    
    for i in range(100):
        door_servo.value = target_angle
        sleep(0.05)
        
    
#    close_door(0.25)
    
    
    #program()

if __name__ == "__main__":
    main()