
from flask import Flask, request, jsonify
import threading
import time
from robot_wheels import MyfirstRobot
from sensor_failsafe_system import SensorSystem
from mid_level_logic import FRONT, LEFT, RIGHT, BACK, get_safe_value


app = Flask (__name__)

allbert = MyfirstRobot()
sensors = SensorSystem()

current_direction = "stop"
shutdown_signal = threading.Event()

sensor_lock = threading.Lock()
movement_lock = threading.Lock()


def manual_safety_monitor(): # while moving, continue to monitor movement, stop if needed
    global current_direction

    while not shutdown_signal.is_set():

        with movement_lock:
            if current_direction == "move_forward":

                with sensor_lock:
                    states = sensors.update_all()
                    data_for_front = get_safe_value(sensors=sensors, name=FRONT, value=states[FRONT])

                    if not data_for_front:
                        allbert.stop()
                        current_direction = "stop"


            elif current_direction == "pivot_turn_left":
                with sensor_lock:
                    states = sensors.update_all()
                    data_for_left = get_safe_value(sensors=sensors, name=LEFT, value=states[LEFT])

                    if not data_for_left:
                        allbert.stop()
                        current_direction = "stop"


            elif current_direction == "pivot_turn_right":
                with sensor_lock:
                    states = sensors.update_all()
                    data_for_right = get_safe_value(sensors=sensors, name=RIGHT, value=states[RIGHT])

                    if not data_for_right:
                        allbert.stop()
                        current_direction = "stop"


            elif current_direction == "move_backward":
                with sensor_lock:
                    states = sensors.update_all()
                    data_for_back = get_safe_value(sensors=sensors, name=BACK, value=states[BACK])

                    if not data_for_back:
                        allbert.stop()
                        current_direction = "stop"

        time.sleep(0.05)



def command_helper(func_name, direction, needs_speed=True): # initial safety check, start movement
    global current_direction

    if func_name == "stop":

        with movement_lock:
            direction()
            current_direction = func_name
        return jsonify({"status": "ok", "action": func_name})

    with movement_lock:

        with sensor_lock:

            states = sensors.update_all()

            data_for_front = get_safe_value(sensors=sensors, name=FRONT, value=states[FRONT])
            data_for_left = get_safe_value(sensors=sensors, name=LEFT, value=states[LEFT])
            data_for_right = get_safe_value(sensors=sensors, name=RIGHT, value=states[RIGHT])
            data_for_back = get_safe_value(sensors=sensors, name=BACK, value=states[BACK])


        if not data_for_front and func_name == "move_forward":
            allbert.stop()
            current_direction = "stop"
            return jsonify({"status": "blocked", "action": func_name})


        elif not data_for_left and func_name == "pivot_turn_left":
            allbert.stop()
            current_direction = "stop"
            return jsonify({"status": "blocked", "action": func_name})


        elif not data_for_right and func_name == "pivot_turn_right":
            allbert.stop()
            current_direction = "stop"
            return jsonify({"status": "blocked", "action": func_name})


        elif not data_for_back and func_name == "move_backward":
            allbert.stop()
            current_direction = "stop"
            return jsonify({"status": "blocked", "action": func_name})

        if needs_speed:
            data = request.get_json()

            if data is None:
                data = {}
            speed = data.get("speed", 60)

            direction(speed)
            current_direction = func_name # store direction and then passed into the return for the endpoint
        return jsonify({"status": "ok", "action": func_name, "speed": speed})




@app.route("/move_forward", methods=["POST"])
def move_forward():
    return command_helper(func_name="move_forward", direction=allbert.move_forward) # for clarity, assign param to arg


@app.route("/pivot_turn_left", methods=["POST"])
def pivot_turn_left():
    return command_helper(func_name="pivot_turn_left", direction=allbert.pivot_turn_left)


@app.route("/pivot_turn_right", methods=["POST"])
def pivot_turn_right():
    return command_helper(func_name="pivot_turn_right", direction=allbert.pivot_turn_right)


@app.route("/move_backward", methods=["POST"])
def move_backward():
    return command_helper(func_name="move_backward", direction=allbert.move_backward)


@app.route("/stop", methods=["POST"])
def stop():
    return command_helper(func_name="stop", direction=allbert.stop, needs_speed=False)





if __name__ == "__main__":
    safety_thread = threading.Thread(target=manual_safety_monitor)
    safety_thread.start()
    try:
        app.run(host="0.0.0.0")
    finally:
        shutdown_signal.set()
        safety_thread.join()
        allbert.stop()




