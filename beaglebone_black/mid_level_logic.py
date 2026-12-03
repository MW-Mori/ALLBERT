
import time
import logging

from sensor_failsafe_system import FRONT, LEFT, RIGHT, BACK

logger = logging.getLogger("mid_level")


def get_safe_value(sensors, name, value): # check value from sensor fail system.
    if not sensors.failsafe.allow_passage(name): # if not true
        logger.error(f"Sensor Unhealthy. The {name} sensor isn't behaving as it should")
        return False

    if value is None:
        logger.error(f"Invalid sensor data. The {name} sensor returned None")
        return False

    logger.debug(f"{name} sensor is healthy. Sensor value: {value}")
    return value

def advance(robot, sensors):

    states = sensors.update_all()
    data_for_front = get_safe_value(sensors=sensors, name=FRONT, value=states[FRONT])

    if data_for_front:
        robot.move_forward()
        logger.debug("Front path clear. Moving forward")

        return "Continue"

    else:
        logger.info("Front path unavailable. Checking alternate routes")
        result = front_obstacle(robot, sensors)

        return result


def front_obstacle(robot, sensors): # params here represent the "object" robot in a high_level logic like autonomous

    states = sensors.update_all()

    back = states[BACK]

    data_for_back = get_safe_value(sensors=sensors, name=BACK, value=back)


    if data_for_back:
        robot.move_backward()
        time.sleep(2.0)
        robot.stop()

        logger.info("Front isn't clear, moving backward.")

        states = sensors.update_all()

        left = states[LEFT]
        right = states[RIGHT]

        data_for_left = get_safe_value(sensors=sensors, name=LEFT, value=left)
        data_for_right = get_safe_value(sensors=sensors, name=RIGHT, value=right)

        if data_for_left and data_for_right:
            robot.pivot_turn_left()
            time.sleep(2.0)
            robot.stop()
            logger.info("Left and right paths clear. Turning left")

            return "Continue"

        elif data_for_right:
            robot.pivot_turn_right()
            time.sleep(2.0)
            robot.stop()

            logger.info("Right path clear. Turning right")

            return "Continue"

        elif data_for_left:
            robot.pivot_turn_left()
            time.sleep(2.0)
            robot.stop()
            logger.info("Left path clear. Turning left")

            return "Continue"

        else:
            logger.info("All paths unavailable. Attempting escape")
            result = escape(robot, sensors)
            return result

    else:
        robot.stop()
        logger.info("Rear path unavailable. Stopping patrol.")
        return "Stop"


def escape(robot, sensors):

    states = sensors.update_all()

    back = states[BACK]

    data_for_back = get_safe_value(sensors=sensors, name=BACK, value=back)

    if data_for_back:
        robot.move_backward()
        time.sleep(0.5)
        robot.stop()
        logger.info("Escape successful. Backed up and stopped")

        return "Continue"

    else:
        robot.stop()
        logger.info("No safe movement available: all directions blocked")

        return "Stop"


def stop(robot):
    robot.stop()



"""This update_all method from sensor_system is snapshot sensor reading...
so it powerful but it shouldn't alsways be used... other times use event based"""