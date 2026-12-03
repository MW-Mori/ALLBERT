
import time
import datetime
import logging
from mid_level_logic import advance, stop

logger = logging.getLogger("high_level_autonomous")


class AutonomousSchedule:
    def __init__(self, robot, sensors):  # this is referencing the robot moving class not inheriting from it
        self.robot = robot
        self.sensors = sensors
        self.active = False


    def patrol_time(self):
        now = datetime.datetime.now()
        start_time = now.replace(hour=15, minute=0, second=0, microsecond=0)
        ending_time = now.replace(hour=18, minute=3, second=0, microsecond=0)

        return start_time, ending_time

    def patrol(self):
        start, end = self.patrol_time()
        now = datetime.datetime.now()
        while now < start:
            self.active = False
            time.sleep(10)
            now = datetime.datetime.now()

        if now >= start and now <= end:
            self.active = True
            logger.info("Patrol started")
            while self.active:
                now = datetime.datetime.now()

                if now >= end:
                    self.stop_patrol()
                    logger.info("Patrol stopped: scheduled patrol timeframe has ended")

                else:
                    result = advance(robot=self.robot, sensors=self.sensors)

                    if result == "Stop":
                        self.stop_patrol()

                    elif result == "Continue":
                        time.sleep(0.2)

                    else:
                        logger.error(f"Unexpected movement: {result}")
                        stop(robot=self.robot)
                        time.sleep(0.5)


        else:
            self.active = False


    def stop_patrol(self):
        self.active = False
        stop(robot=self.robot)






