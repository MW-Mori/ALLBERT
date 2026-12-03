

from low_level_sensor import front_is_clear, left_is_clear, right_is_clear, back_is_clear
from functools import wraps
import logging

logger = logging.getLogger("sensor_failsafe_system")



FRONT = "front"
LEFT = "left"
RIGHT = "right"
BACK = "back"




class FailSafe:

    def __init__(self):
        self.sensors_status = {
            FRONT: True,
            LEFT: True,
            RIGHT: True,
            BACK: True
        }

    def update_sensor(self, sensor_name, status):
        if sensor_name not in self.sensors_status:
            raise KeyError(f"Unknown sensor: {sensor_name}")
        old_satus = self.sensors_status[sensor_name]
        if old_satus != status:
            if not status:
                logger.error(f"{sensor_name} sensor became unhealthy")

            else:
                logger.info(f"{sensor_name} sensor has recovered")

        self.sensors_status[sensor_name] = status


    def allow_passage(self, name):
        return self.sensors_status.get(name, False) 



def safe_sensor(sensor):

    def decorator(func):

        @wraps(func)
        def wrapper(self, *args, **kwargs):

            try:
                value = func(self, *args, **kwargs)

                if value is None:
                    self.failsafe.update_sensor(sensor, False)
                    logger.error(f"{sensor} sensor returned unusable data: None")
                    return None

                else:
                    self.failsafe.update_sensor(sensor, True)
                    logger.debug(f"{sensor} sensor read was successful: {value}")
                    return value

            except Exception as e:
                self.failsafe.update_sensor(sensor, False)
                logger.error(f"The {sensor} sensor has encountered an error and has reported {e}")
                return None

        return wrapper

    return decorator



class SensorSystem:
    def __init__(self):
        self.failsafe = FailSafe()

    @safe_sensor(FRONT)
    def front(self):
        return front_is_clear()

    @safe_sensor(LEFT)
    def left(self):
        return left_is_clear()

    @safe_sensor(RIGHT)
    def right(self):
        return right_is_clear()

    @safe_sensor(BACK)
    def back(self):
        return back_is_clear()

    def update_all(self):
        return {
            FRONT: self.front(),
            LEFT: self.left(),
            RIGHT: self.right(),
            BACK: self.back()
        }


