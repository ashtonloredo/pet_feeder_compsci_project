import RPi.GPIO as GPIO
from time import sleep, monotonic

DEBUG = False
SETTLE_TIME = 2
CALIBRATIONS = 5
CALIBRATION_DELAY = 1
TRIGGER_TIME = 0.00001
SPEED_OF_SOUND = 343
TIMEOUT = 0.04

TRIG = 18
ECHO = 27

GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

def wait_for_pin(pin, state, timeout):

    start_wait = monotonic()
    while GPIO.input(pin) != state:
        if monotonic() - start_wait > timeout:
            return False
    return True

def get_distance():

    GPIO.output(TRIG, GPIO.LOW)
    sleep(0.000002)

    GPIO.output(TRIG, GPIO.HIGH)
    sleep(TRIGGER_TIME)
    GPIO.output(TRIG, GPIO.LOW)

    # Wait for ECHO to become HIGH.
    if not wait_for_pin(ECHO, GPIO.HIGH, TIMEOUT):
        raise RuntimeError("Timed out waiting for ECHO to go HIGH.")

    start_time = monotonic()

    # Wait for ECHO to become LOW.
    if not wait_for_pin(ECHO, GPIO.LOW, TIMEOUT):
        raise RuntimeError("Timed out waiting for ECHO to go LOW.")

    end_time = monotonic()

    duration = end_time - start_time

    distance = (duration * SPEED_OF_SOUND * 100) / 2

    return distance

def calibrate():

    print("Calibrating...")
    print("Place the sensor a measured distance away from an object.")

    known_distance = float(input("Measured distance in cm: "))

    print("Getting calibration measurements...")

    distance_total = 0

    for i in range(CALIBRATIONS):
        distance = get_distance()
        distance_total += distance
        
        if DEBUG:
            print(f"Measurement {i + 1}: {distance:.2f} cm")
        
        sleep(CALIBRATION_DELAY)
    
    distance_avg = distance_total / CALIBRATIONS
    correction_factor = known_distance / distance_avg

    if DEBUG:
        print(f"Average reading: {distance_avg:.2f} cm")
        print(f"Correction factor: {correction_factor:.4f}")
    print("Calibration complete.\n")
    return correction_factor

def main():
    print(f"Waiting for sensor to settle ({SETTLE_TIME}s)...")

    GPIO.output(TRIG, GPIO.LOW)

    sleep(SETTLE_TIME)

    correction_factor = calibrate()

    input("Press Enter to begin measuring...")
    print("Getting measurements:")

    while True:
        print("Measuring...")
        distance = get_distance() * correction_factor
        distance = round(distance, 2)
        print(f"Distance measured: {distance} cm")
        again = input("Get another measurement? (Y/n): ")
        if again not in ["", "y", "Y", "yes", "Yes", "YES"]:
            break
            print("Done.")

if __name__ == "__main__":
    try:
        main()
    finally:
        GPIO.cleanup()
