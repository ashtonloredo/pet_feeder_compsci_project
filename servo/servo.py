from gpiozero import Servo
from time import sleep

door_servo = None

def door_servo_setup():
    global door_servo
    servo = Servo(6)
    
    door_servo = servo
    return servo

def open_door(time):
    servo = door_servo_setup()    
    servo.min()
    sleep(time)
    
def close_door(time):
    servo = door_servo_setup()
    servo.max()
    sleep(time)

def feeder_servo_setup():
    feeder_servo = Servo(23)
    return feeder_servo

def feeder_servo_forward(time):
    servo = feeder_servo_setup()
    servo.max()
    sleep(time)

def feeder_servo_backward(time):
    servo = feeder_servo_setup()
    servo.min()
    sleep(time)

def main():
    pass
    
if __name__ == "__main__":
    main()