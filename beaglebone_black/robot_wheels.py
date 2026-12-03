

from safe_utility import safe_method
import Adafruit_BBIO.GPIO as GPIO
import Adafruit_BBIO.PWM as PWM
import logging

logger = logging.getLogger("robot_wheels")


WHEELS = {
    "left_wheels" : ("P8_7", "P8_8", "P9_14"),
    "right_wheels" : ("P8_15", "P8_16", "P9_16"),
}




STANDBY = "P8_20"

PWM_FREQUENCY = 20000


class MyfirstRobot:
    def __init__(self,):
        self.wheels = WHEELS



        try:

            for fwd, bck, pwm_pin in self.wheels.values():
                GPIO.setup(fwd, GPIO.OUT)
                GPIO.output(fwd, GPIO.LOW)
                GPIO.setup(bck, GPIO.OUT)
                GPIO.output(bck, GPIO.LOW)
                PWM.start(pwm_pin, 0.0, PWM_FREQUENCY)

            GPIO.setup(STANDBY, GPIO.OUT)
            GPIO.output(STANDBY, GPIO.HIGH)

            logger.info("Motor control initialized successfully")

        except Exception as e:
            logger.error(f"Motor control initialization failed: {e}")


            try:
                PWM.cleanup()
                GPIO.cleanup()

            except Exception as cleanup_error:
                logger.error(f"hardware cleanup failed after Initialization error: {cleanup_error}")

            raise



    def clamp_speed(self, speed):
        s = float(speed)

        if s < 0:
            s = 0.0
        elif s > 100:
            s = 100.0

        return s


    @safe_method
    def set_forward(self, fwd, bck, pwm_pin, speed):
        s = self.clamp_speed(speed)
        GPIO.output(fwd, GPIO.HIGH)
        GPIO.output(bck, GPIO.LOW)
        PWM.set_duty_cycle(pwm_pin, s)

    @safe_method
    def set_backward(self, fwd, bck, pwm_pin, speed):
        s = self.clamp_speed(speed)
        GPIO.output(fwd, GPIO.LOW)
        GPIO.output(bck, GPIO.HIGH)
        PWM.set_duty_cycle(pwm_pin, s)

    @safe_method
    def set_stop_all_wheels(self, fwd, bck, pwm_pin):
        GPIO.output(fwd, GPIO.LOW)
        GPIO.output(bck, GPIO.LOW)
        PWM.set_duty_cycle(pwm_pin, 0.0)


    def move_forward(self, speed=60):
        for fwd, bck, pwm_pin in self.wheels.values():
            self.set_forward(fwd,bck, pwm_pin, speed)

        logger.debug("Forward motor command executed")


    def move_backward(self, speed=60):
        for fwd, bck, pwm_pin in self.wheels.values():
            self.set_backward(fwd,bck, pwm_pin, speed)

        logger.debug("Backward motor command executed")


    def pivot_turn_left(self, speed=60):
        fwd, bck, pwm_pin = self.wheels["left_wheels"]
        self.set_backward(fwd, bck, pwm_pin, speed)

        fwd, bck, pwm_pin = self.wheels["right_wheels"]
        self.set_forward(fwd, bck, pwm_pin, speed)

        logger.debug("Left pivot command executed")


    def pivot_turn_right(self, speed=60):
        fwd, bck, pwm_pin = self.wheels["left_wheels"]
        self.set_forward(fwd, bck, pwm_pin, speed)

        fwd, bck, pwm_pin = self.wheels["right_wheels"]
        self.set_backward(fwd, bck, pwm_pin, speed)

        logger.debug("Right pivot command executed")



    def swing_left(self, speed=60):
        fwd, bck, pwm_pin = self.wheels["left_wheels"]
        self.set_stop_all_wheels(fwd, bck, pwm_pin)

        fwd, bck, pwm_pin = self.wheels["right_wheels"]
        self.set_forward(fwd, bck, pwm_pin, speed)

        logger.debug("Left swing command executed")


    
    def swing_right(self, speed=60):
        fwd, bck, pwm_pin = self.wheels["right_wheels"]
        self.set_stop_all_wheels(fwd, bck, pwm_pin)

        fwd, bck, pwm_pin = self.wheels["left_wheels"]
        self.set_forward(fwd, bck, pwm_pin, speed)

        logger.debug("Right swing command executed")



    def stop(self):
        for fwd, bck, pwm_pin in self.wheels.values():
            self.set_stop_all_wheels(fwd, bck, pwm_pin)

        logger.debug("Motor stop command executed")


    def shutdown(self):
        self.stop()
        for _, _, pwm_pin in self.wheels.values():
            PWM.stop(pwm_pin)
        PWM.cleanup()
        GPIO.cleanup()






