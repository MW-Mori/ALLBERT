

from robot_wheels import MyfirstRobot
from high_level_autonomous import AutonomousSchedule
from sensor_failsafe_system import SensorSystem
import logging

logger = logging.getLogger("Robot_life")

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")


def robot_movement():

    logger.info("ALLBERT system starting")
    allbert = None

    try:
        allbert = MyfirstRobot()
        sensors = SensorSystem()
        autonomy = AutonomousSchedule(robot=allbert, sensors=sensors)
        autonomy.patrol()

    except Exception as e:
        logger.error(f"ALLBERT system error: {e}")
        raise


    finally:
        if allbert is not None:
            allbert.shutdown()
            logger.info("ALLBERT system has shut down")

# makes notes on both the try and except for the runner script and the possible failed class init...deep


if __name__ == '__main__':
    robot_movement()


