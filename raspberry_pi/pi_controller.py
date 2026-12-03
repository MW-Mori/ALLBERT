

from flask import Flask, request, render_template, redirect, url_for, flash, session
import requests
import os
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

BEAGLEBONE_URL = os.getenv("BBB_URL")

VALID_USERNAME = os.getenv("ORIGINAL_USER") # pulling from .env file
VALID_PASSWORD = os.getenv("ORIGINAL_PASSWORD") # pulling from .env file





def login_required(protected_function):
    def wrapping(*args, **kwargs):
        print("SESSION CHECK:", dict(session))
        if not session.get("logged_in"):
            return redirect(url_for("login"))
    wrapping.__name__ = protected_function.__name__
    return wrapping



@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user_name = request.form.get("username")
        password = request.form.get("password")

        if user_name == VALID_USERNAME and password == VALID_PASSWORD:
            session["logged_in"] = True
            session["user"] = user_name
            return redirect(url_for("dashboard"))

        else:
            print("The user was unsuccessful in logging in")
            return render_template("login.html", error="Invalid Credentials")

    elif request.method == "GET":
        return render_template("login.html")

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    user_name = session.get('user')
    print(f"User {user_name} has logged out...")
    session.clear()
    return redirect(url_for("login"))



def helper_to_beaglebone(command, params):
   try:
       full_url = f"{BEAGLEBONE_URL}{command}"
       response = requests.post(full_url, json=params, timeout=2)
       response.raise_for_status()

       return response.json()

   except requests.RequestException as e:
       return {"status": "error", "message": str(e)}

   except ValueError as e:
       return {"status": "response_error", "message": str(e)}


def send_command_to_beagle_bone(command, needs_speed=True):

    if needs_speed:
        speed = request.form.get("speed", type=int)

        if speed is None:
            speed = 60
        session["current_speed"] = speed
        params = {"speed": speed}

    else:
        params = {}

    return  helper_to_beaglebone(command=command, params=params)


@app.route("/dashboard", methods=["GET"])
@login_required
def dashboard():
    speed = session.get("current_speed", 60)
    user_name = session.get("user")
    return render_template("Web_App_and_Robot_UI.html", user=user_name, speed=speed)


@app.route("/move_forward", methods=["POST"])
@login_required
def move_forward():
    result = send_command_to_beagle_bone(command="/move_forward")

    if result["status"] == "error":
        flash("Could not reach BeagleBone", "error")

    elif result["status"] == "response_error":
        flash("BeagleBone returned an invalid response", "error")

    elif result["status"] == "blocked":
        flash("Forward movement blocked by sensor.", "error")

    else:
        flash(f"Forward command was successful. Speed is: {session['current_speed']}", "Success")

    return redirect(url_for("dashboard"))


@app.route("/pivot_turn_left", methods=["POST"])
@login_required
def pivot_turn_left():
    result = send_command_to_beagle_bone(command="/pivot_turn_left")

    if result["status"] == "error":
        flash("Could not reach BeagleBone", "error")

    elif result["status"] == "response_error":
        flash("BeagleBone returned an invalid response", "error")

    elif result["status"] == "blocked":
        flash("Left movement blocked by sensor.", "error")

    else:
        flash(f"The left turn command was successful. Speed is: {session['current_speed']}", "success")

    return redirect(url_for("dashboard"))


@app.route("/pivot_turn_right", methods=["POST"])
@login_required
def pivot_turn_right():
    result = send_command_to_beagle_bone(command="/pivot_turn_right")

    if result["status"] == "error":
        flash("Could not reach BeagleBone", "error")

    elif result["status"] == "response_error":
        flash("BeagleBone returned an invalid response", "error")

    elif result["status"] == "blocked":
        flash("Right movement blocked by sensor.", "error")

    else:
        flash(f"The right turn command was successful. Speed is: {session['current_speed']}", "success")

    return redirect(url_for("dashboard"))


@app.route("/move_backward", methods=["POST"])
@login_required
def move_backward():
    result = send_command_to_beagle_bone(command="/move_backward")

    if result["status"] == "error":
        flash("Could not reach BeagleBone", "error")

    elif result["status"] == "response_error":
        flash("BeagleBone returned an invalid response", "error")

    elif result["status"] == "blocked":
        flash("Backward movement blocked by sensor.", "error")

    else:
        flash(f"The move backward command was successful. Speed is: {session['current_speed']}", "success")

    return redirect(url_for("dashboard"))


@app.route("/stop", methods=["POST"])
def stop():
    result = send_command_to_beagle_bone(command="/stop", needs_speed=False)

    if result["status"] == "error":
        flash("Could not reach BeagleBone", "error")

    elif result["status"] == "response_error":
        flash("BeagleBone returned an invalid response", "error")

    else:
        flash(f"The stop command was successful.")

    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)