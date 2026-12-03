
import Adafruit_BBIO.GPIO as GPIO


KY_FRONT = "P8_26"
KY_LEFT = "P9_12"
KY_RIGHT = "P9_15"
KY_BACK = "P9_23"
GPIO.setup(KY_FRONT, GPIO.IN)
GPIO.setup(KY_LEFT, GPIO.IN)
GPIO.setup(KY_RIGHT, GPIO.IN)
GPIO.setup(KY_BACK,GPIO.IN)

# for the ky sensor it returns 0 or 1.  0 for view is obstructed and 1 for clear
def ky_front_sensor_helper():
    value = GPIO.input(KY_FRONT)
    if value == 1:
        return True

    else:
        return False


def ky_left_sensor_helper():
    value = GPIO.input(KY_LEFT)
    if value == 1:
        return True

    else:
        return False


def ky_right_sensor_helper():
    value = GPIO.input(KY_RIGHT)
    if value == 1:
        return True

    else:
        return False


def ky_back_sensor_helper():
    value = GPIO.input(KY_BACK)
    if value == 1:
        return  True

    else:
        return  False


# these here are shorter semantic names

def front_is_clear():
    return ky_front_sensor_helper()


def left_is_clear():
    return ky_left_sensor_helper()


def right_is_clear():
    return ky_right_sensor_helper()


def back_is_clear():
    return ky_back_sensor_helper()




