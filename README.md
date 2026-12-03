# ALLBERT
A custom autonomous mobile robot built from the ground up using Python, a BeagleBone Black and a Raspberry Pi, with layered hardware control, decision logic and safety systems.

## Project Overview

ALLBERT began from my interest in programming and the idea that software can bring a physical machine to life. I wanted to take the logic I was used to creating in code and apply it to something physical—a robot that could sense its environment, make decisions and act on those decisions through movement.

The goal for ALLBERT is to explore how software and hardware work together in a complete robotic system. Rather than relying on a prebuilt robotics framework, I am developing the control system myself, from direct motor and sensor interaction to decision-making and autonomous behavior.

## Project Demonstrations

### Remote Control Demonstration

Demonstrates ALLBERT's web dashboard, directional movement controls, and adjustable motor speed.

[Watch ALLBERT Remote Control Demonstration](https://drive.google.com/file/d/1phj2_3qG5ob2mob14lCAh-AAcfSP9Qmd/view?usp=sharing)

### Autonomous Patrol Demonstration

Demonstrates ALLBERT's autonomous navigation, obstacle detection, and sensor-based movement decisions.

[Watch ALLBERT Autonomous Patrol Demonstration](https://drive.google.com/file/d/16ahz7arKZgMNu8i_W7zhPBn2W8vJzn1a/view?usp=sharing)

## Project Goals

The primary goal of ALLBERT is to operate autonomously by navigating its environment, detecting obstacles, and making decisions about how to move around them without requiring constant human control.

To accomplish this, ALLBERT is being developed to:

- Sense obstacles from multiple directions using onboard sensors.
- Interpret sensor information and make movement decisions based on the robot's current surroundings.
- Translate those decisions into controlled physical movement through the motor-control system.
- Respond safely to sensor failures and other conditions where movement may be unsafe.
- Maintain a clear separation between hardware control, decision-making and autonomous behavior through layered software architecture.
- Use a control system developed from the ground up rather than relying on a prebuilt robotics framework such as ROS.

## System Architecture

ALLBERT uses a layered architecture that separates high-level autonomous behavior, mid-level decision logic, and low-level hardware control. This separation allows each layer to have a clearly defined responsibility while still working together as a complete robotic system.

The software architecture is divided into three primary layers:

- **High-level Autonomous Layer:** Coordinates ALLBERT's overall autonomous behavior and determines what the robot should attempt to do.
- **Mid-Level Logic Layer:** Interprets sensor states and applies decision-making logic to determine appropriate actions, such as advancing, turning or escaping from a blocked path.
- **Low-Level Hardware Layer:** This layer interfaces directly with the physical hardware, translating movement commands into GPIO and PWM signals used to control the motors.

### Computing Architecture

ALLBERT uses both a Beaglebone Black and a Raspberry Pi 3B+, with each computer assigned a different role within the system. The BeagleBone Black serves as the primary hardware-control computer, handling direct interaction with the robot's motors and sensors through GPIO and PWM capabilities. The Raspberry Pi 3B+ serves as the higher-level interface computer, providing the foundation for ALLBERT's web dashboard and communication with the hardware-control system.

## Hardware

ALLBERT's hardware was selected and assembled with an emphasis on reliable control, modularity, safety, and the ability to troubleshoot or modify individual parts of the system. Many of these hardware decisions evolved as the robot was built and tested with each decision addressing a specific electrical, mechanical or control requirement.

ALLBERT did not begin as a robot designed entirely from a predetermined parts list. The project started with a robotics kit that was given to me. I soon realized that as the build developed, I would need different parts that the kit did not offer and that some of the original components did not fit my vision for ALLBERT. I chose to keep only a small number of the original kit's components and build the rest of the system around parts selected from different sources. I eventually purchased two additional robotics kits, different from the original, so I could use and combine specific pieces from them to construct the base I envisioned for ALLBERT.

As a result, ALLBERT became a custom combination of hardware that was never originally designed to work together as a single system. Building ALLBERT meant learning how to make these different components work together. Along the way, I had to solve compatibility and mounting problems, learn new methods of wiring and assembly, reconsider earlier decisions when something did not work as expected, and redesign portions of the robot as new challenges appeared. The hardware choices documented below reflect that process and explain not only what I used, but why I chose each solution.

![ALLBERT Motor Installation](images/hardware/20250911_164052.jpg)

![ALLBERT Chassis Assembly](images/hardware/20250911_184337.jpg)

![ALLBERT Standoff Installation](images/hardware/20250911_203242.jpg)


### Hardware Decisions

#### Perfboard

One of my first hardware challenges was figuring out how the motor controller and its required wiring would become a secure part of ALLBERT. The motor controller needed to connect to several parts of the electrical system, but I also needed a way to organize those connections and securely mount the controller to the robot's base.

I initially considered using a solderless breadboard. However, as I learned more about its role in prototyping and testing, I decided that I wanted ALLBERT's final electrical system to use a more permanent construction method. This led me to using a Perfboard, even though I had never used one or soldered before and was initially uncomfortable with the idea of soldering.

The transition was not immediate. One of the first approaches I considered involved soldering wires directly to the motor controller's pins. In practice, the wires and solder were too cumbersome for the small pins, making the connections awkward, fragile, and difficult to secure. Rather than continuing with a connection method that did not work well physically, I reconsidered how the motor controller should interface with the rest of the electrical system.

Using Perfboard ultimately gave the motor controller a secure physical home, kept the electrical assembly organized, and made it easier to mount to ALLBERT's base. More importantly, it allowed the motor-control assembly to become a permanent part of the robot rather than remaining a temporary prototype.

![ALLBERT Perfboard Connections](images/hardware/20260805_110047.jpg)

![ALLBERT Perfboard Wiring](images/hardware/20260807_120911.jpg)


#### Screw Terminal Blocks

As ALLBERT's electrical system grew, I realized that I needed a central location for connections that would be shared across multiple components. There were only so many connection points available directly on the individual boards, and although I understood that certain connections needed to be distributed throughout the robot, I initially could not visualize how to organize that distribution cleanly.

Screw terminal blocks provided the missing piece. They offered a secure central connection point where wiring that shared a common electrical connection could be brought together and then distributed to the components that needed it. I ultimately used two terminal blocks: one for ALLBERT's 3.3V logic power rail and another for the common ground rail.

Implementing the terminal blocks also presented another practical challenge. Some of the jumper wires from the BeagleBone Black and motor-control area were not long enough to reach the location of the terminal blocks. This required me to learn how to extend wiring by stripping insulation, preparing the conductors carefully, and creating secure crimped connections without leaving the wire strands frayed or exposed.

The terminal blocks ultimately made ALLBERT's electrical system cleaner, more organized, and easier to modify. Instead of connections appearing to be placed wherever space was available, each connection had a defined location and purpose. This supported a design approach that I continued throughout the build: keep the system clean, organized, understandable, and easy to readjust when changes are necessary.

![ALLBERT Lower Chassis Assembly](images/hardware/20260618_122258.jpg)

![ALLBERT Terminal Block Integration](images/hardware/20260620_215621.jpg)

![ALLBERT Terminal Block Connections](images/hardware/20260807_120903.jpg)

![ALLBERT Terminal Block Wiring](images/hardware/20260807_120914.jpg)


#### Standoffs and Physical Mounting

Once the perfboard became the foundation for ALLBERT's motor-control and electrical assembly, I needed a way to securely mount it to the robot's base while keeping the electronics accessible. The selection of mounting hardware available to me was somewhat limited, so I focused on finding a solution that was practical, reliable, and appropriate for the design.

I chose plastic standoffs rather than metal ones. In addition to supporting and raising the perfboard from the robot's base, the nonconductive material eliminated an unnecessary conductive path near the electrical system. This was important to me because I wanted to remain conscious of future wiring changes and reduce the possibility of an exposed connection accidentally contacting conductive mounting hardware.

The standoffs allowed the perfboard to function as more than a board holding individual components. Once mounted, it became a secure physical platform for ALLBERT's electrical system, including the motor controller and its surrounding connections. Raising and securing the assembly also made it easier to access the motor controller, connect and adjust jumper wires, and route wiring without the perfboard moving around during changes.

This approach gave the electrical system a defined location within ALLBERT while keeping it accessible for future adjustments, supporting the same clean, organized, and serviceable design approach used throughout the build.

![ALLBERT Standoff Extension](images/hardware/20250911_203509.jpg)

![ALLBERT Multilevel Chassis](images/hardware/20260621_005846.jpg)

![ALLBERT Upper Chassis Plate](images/hardware/20260620_225453.jpg)


#### TB6612FNG Motor Controller

When I began working with ALLBERT's TT motors, one of the first problems I encountered was simply determining how the motors would connect to and be controlled by the rest of the system. The motors had their own wiring, but there was no appropriate place to connect them directly to the BeagleBone Black. Researching how DC motors are controlled led me to motor controllers and eventually to the TB6612FNG.

During my research, I compared the TB6612FNG with alternatives such as the L298N and found the TB6612FNG to be a better fit for the project. Another consideration at the time was soldering. I had never soldered before and was not yet comfortable doing it, so finding a motor controller with its pins already installed influenced my decision. Ironically, as ALLBERT developed, I eventually learned to solder and incorporated soldering extensively into the finished electrical assembly.

The TB6612FNG serves as the interface between ALLBERT's control computer and its motors. The BeagleBone Black determines how the robot should move and sends low-power direction and PWM control signals to the motor controller. The TB6612FNG then uses the separate motor power supply to drive the motors according to those commands.

ALLBERT uses four TT motors, while the TB6612FNG provides two motor-control channels. I organized the motors into left and right sides, with the two motors on each side operating together through one channel. This arrangement made sense because ALLBERT's wheels do not physically pivot left or right like the steering wheels of a conventional car. Instead, the robot changes direction by controlling the movement of its left and right sides differently. One side can move differently from, or opposite to, the other side to produce turning and pivoting behavior.

This configuration allowed a two-channel motor controller to provide the movement control needed for ALLBERT while keeping the motor-control architecture straightforward and consistent with the robot's physical design.

![ALLBERT TB6612FNG Motor Controller](images/hardware/tb6612fng_motor_driver.jpg)

![ALLBERT Motor Controller Mounted on Perfboard](images/hardware/motor_driver_perfboard.jpg)

![ALLBERT Motor Controller Perfboard Side View](images/hardware/motor_driver_perfboard_side.jpg)

#### Power System

When I began designing ALLBERT's power system, I did not initially know that the motors and control electronics should be powered separately. Through research and development of the motor-control system, I learned that the motors and computing hardware have different electrical requirements and that separating their power supplies would provide a cleaner and more appropriate power architecture.

For the BeagleBone Black and Raspberry Pi 3B+, I chose an Anker power bank. My available options were limited, and I needed a portable power solution that could accommodate the different USB connections required by both computers. Using the appropriate USB cables allowed one portable power source to support the computing side of ALLBERT without relying on the motor power supply.

The four TT motors receive their power separately through the TB6612FNG motor controller. For the motor supply, I used a six-slot AA battery holder containing four AA batteries and two dummy cells. Although the holder could physically accommodate six batteries, I deliberately chose four active cells to provide approximately 6V rather than supplying the approximately 9V that six fresh 1.5V cells could produce. This allowed me to operate the motor system more conservatively while still using the battery holder that fit the physical design of the robot.

Separating the power sources did not mean completely separating the two electrical systems. As I developed the design, I learned that the BeagleBone Black and motor controller still needed a common ground. Sharing this ground provides a common electrical reference so that the motor controller can correctly interpret the control signals sent by the BeagleBone Black.

The resulting power architecture separates the computing and motor loads while still allowing both sides of ALLBERT to communicate through a shared electrical reference. It also gives each part of the robot a power source appropriate for its role rather than attempting to operate the entire system from a single supply.

![ALLBERT Motor Battery Pack](images/hardware/20260829_112955.jpg)

![ALLBERT Power Bank](images/hardware/power_bank.jpg)

#### Wiring and Connections

As ALLBERT's electrical system became more complex, I learned that different types of electrical connections did not necessarily require the same type or size of wire. Connections carrying power may need larger conductors because they can carry more current, while GPIO and other control signals carry much smaller currents and can use thinner wiring. I applied this distinction throughout the robot rather than attempting to use one type of wire for every connection.

The physical layout also required me to adapt some of the wiring. Several existing jumper wires were not long enough to reach their intended destinations, so I learned how to extend wiring by carefully stripping insulation, preparing the conductors, and creating secure crimped connections. In some cases, this also required joining wiring of different sizes when the available connections required it.

Another priority was keeping portions of ALLBERT's wiring removable. I did not want every connection permanently soldered in place because I wanted the robot to remain adaptable. If I later change the chassis, increase the robot's size, replace damaged wiring, change its physical design, or replace a component, I want to be able to reuse working portions of the existing electrical system rather than rebuilding the robot from the beginning.

This led me to use jumper wires, headers, connectors, and terminal connections where appropriate. Low-current sensor and control signals could use jumper-style connections between the sensors, BeagleBone Black, and motor-controller control inputs, while shared 3.3V power and ground connections were organized through the screw terminal blocks. Motor output connections from the TB6612FNG were also designed with serviceability in mind so that the motor wiring could be disconnected or changed without unnecessarily rebuilding the surrounding electrical assembly.

The resulting wiring system reflects an important principle behind ALLBERT's design: individual parts of the robot should be replaceable or modifiable without requiring the entire system to be rebuilt. Keeping the electrical system organized and modular allows future versions of ALLBERT to build upon working subsystems rather than always starting from the beginning.

![ALLBERT Chassis Wiring](images/hardware/20260620_215621.jpg)

![ALLBERT Hardware Integration](images/hardware/20260807_120441.jpg)

#### Sensors

For ALLBERT's obstacle-detection system, I wanted the robot to be able to understand whether movement was possible in each of its four primary directions: front, rear, left, and right. Detecting an obstacle directly in front of the robot would not be enough for autonomous navigation. If the front is blocked, ALLBERT also needs information about the surrounding directions before deciding whether it can turn or back away safely.

I therefore equipped ALLBERT with four directional KY obstacle sensors, with one sensor responsible for each primary direction. I deliberately kept the sensing system relatively simple. For the current version of ALLBERT, the navigation system does not need to identify objects or build a detailed representation of its surroundings. It primarily needs to determine whether a direction is clear or blocked.

The digital output from each sensor can be interpreted by the software as a simple obstacle state. This provides the mid-level decision logic with the information it needs without introducing additional sensing complexity that the current navigation system does not require. More advanced sensors can be incorporated in future versions if ALLBERT eventually requires capabilities such as more precise distance measurement, mapping, or environmental recognition.

Physical placement was also important. Each sensor was positioned to maintain a clear view of the direction it monitors. Wiring and other components were arranged so that they would not unnecessarily obstruct the sensors' detection paths.

This sensor configuration reflects a principle I have followed throughout ALLBERT's development: complexity should serve a purpose. The current sensors provide the information required for the robot's navigation decisions while keeping the hardware and software straightforward and understandable.

![ALLBERT Obstacle Detection Sensors](images/hardware/20251204_172024.jpg)

#### Computing Hardware Integration

One of the early decisions in ALLBERT's development was determining what computer should control the robot. I was interested in both the Raspberry Pi and the BeagleBone Black, but I learned that the BeagleBone Black offered hardware capabilities that made it well suited for embedded control and timing-sensitive interaction with physical hardware.

Rather than choosing one platform and abandoning the other, I began exploring whether the Raspberry Pi and BeagleBone Black could be used together. This led to a larger architectural decision: instead of having one computer responsible for every part of ALLBERT, I could give each computer a dedicated role and allow them to operate together as parts of a larger system.

This separation reflects the same design philosophy I use when writing software. I prefer systems in which individual functions, classes, components, and subsystems have clearly defined responsibilities rather than having one part attempt to perform every task.

Using two computing platforms therefore allows ALLBERT to operate as a collection of specialized subsystems rather than placing every responsibility on a single computer. It also allows those subsystems to develop independently. Changes to the user-facing or network side of ALLBERT do not necessarily require changes to the hardware-control system, and changes to the physical hardware do not necessarily require redesigning the higher-level interface.

The decision to use both computers ultimately became more than a way to incorporate two platforms I was interested in. It became part of ALLBERT's larger modular architecture, where responsibilities are separated according to purpose and individual subsystems work together to form the complete robotic system.

![ALLBERT Raspberry Pi Case](images/hardware/20260128_142122.jpg)

![ALLBERT Raspberry Pi Heatsinks](images/hardware/20260128_144143.jpg)

![ALLBERT Raspberry Pi](images/hardware/20260128_145257.jpg)

![ALLBERT Computing Hardware Placement](images/hardware/20260622_122956.jpg)

![ALLBERT BeagleBone Black](images/hardware/20260711_201312.jpg)

![ALLBERT BeagleBone Black Wiring](images/hardware/20260807_120907.jpg)

## Software

### Software Decisions

#### Layered Software Architecture

ALLBERT's software did not begin as a layered system. The original program consisted primarily of a single Python class containing the GPIO pin assignments and functionality required to control the robot's wheels. At that stage of development, the immediate goal was simply to establish direct software control over the physical hardware.

As the robot developed, I realized that movement could not safely depend on hardware-control code alone. ALLBERT would eventually be making movement decisions based on information received from its sensors. If that information was missing, invalid, or incorrectly handled, the result would not be limited to a software error. The robot could move incorrectly and physically run into a wall or another obstacle.

This led me to begin separating the software into layers with different responsibilities. Rather than allowing one class to receive information, make decisions, and directly control the hardware, I wanted each part of the software to correspond to a specific responsibility within the robotic system.

This architecture also reflects how I prefer to design software generally. I like systems and subsystems in which individual components have clearly defined responsibilities and work together rather than having one part of the program attempt to manage everything.

For ALLBERT, that separation has an additional safety purpose. Information can be evaluated before it ultimately results in physical movement, allowing safety and decision logic to exist between environmental input and hardware action.

The layered architecture therefore developed from both a software-design preference and a physical requirement: as ALLBERT became more autonomous, its software needed a structure that could organize responsibility while reducing the possibility that bad information would lead directly to unsafe movement.

#### Low-Level Hardware Control

The low-level hardware layer contains the operations required to translate movement requests into physical motor behavior. Rather than allowing GPIO and PWM instructions to become scattered throughout the program, I organized hardware operations inside dedicated functions with clearly defined purposes.

Other parts of ALLBERT's software can request a movement such as `move_forward()` without needing to know which GPIO pins must be HIGH or LOW or how PWM must be configured. Those hardware-specific details remain contained within the low-level control code.

I also organized the motors into left and right wheel groups so that common movement operations could work with those groups rather than repeating nearly identical code for each motor. This follows a programming principle I already valued: Don't Repeat Yourself (DRY). When the same behavior is required in multiple places, I prefer to implement the underlying logic once and reuse it.

Motor speed introduced another low-level consideration. PWM duty-cycle values must remain within their valid range, so I created a `clamp_speed()` function that constrains requested speed values between 0 and 100 before they are passed to the PWM system. This prevents an out-of-range value from being sent directly to the hardware-control library.

I also introduced a `@safe_method` decorator around low-level movement operations. Its purpose is to provide an additional layer of protection around GPIO-related operations so that incorrect data or an exception can be handled rather than allowing a hardware-control operation to fail without being accounted for.

The result is a hardware-control interface that keeps GPIO and PWM implementation details contained while providing the rest of ALLBERT's software with reusable movement operations.

#### Mid-Level Decision Logic

The mid-level logic interprets ALLBERT's sensor information and determines which movement is appropriate for the robot's current surroundings. Rather than reacting to a single sensor in isolation, the logic can evaluate combinations of sensor states before selecting an action.

This creates a structured progression through the control system:

`Sensor State → Decision Logic → Movement Request → Hardware Control`

For example, detecting an obstacle in front of ALLBERT does not automatically mean that the robot should always turn in one predetermined direction. The surrounding sensor states can also be evaluated to determine which available movement is appropriate.

Mid-level functions receive the existing robot-control object as a parameter. This allows the decision logic to use capabilities such as `move_forward()` or `pivot_turn_left()` without creating or owning another hardware-control object. The decision logic selects an available action while using the existing low-level interface to carry it out.

I also created an `escape()` behavior for situations where the normal movement process should not continue. Rather than continuing to evaluate increasingly complicated movement conditions, the fallback behavior can stop the robot, back it away from the immediate situation, and end the current process.

This keeps ALLBERT's decision process focused: evaluate the available environmental information, select an appropriate action, and pass that request through the established movement interface.

#### High-Level Autonomous Control

I wanted ALLBERT to be more than a robot that only responds to commands from a remote control or web interface. Part of the original idea behind the project was to give the robot a measure of behavioral identity: the ability to operate autonomously, respond to its surroundings, and produce behavior through its own control system rather than requiring a person to determine every movement.

The high-level autonomous layer coordinates this overall behavior. Instead of directly manipulating GPIO pins or evaluating individual sensor conditions, it determines what ALLBERT should currently be attempting to do and delegates the necessary decisions and actions to the appropriate parts of the control system.

A key part of this design is that high-level intent does not provide unrestricted authority over the robot. An autonomous behavior can request movement, but it cannot force that movement if the conditions required for the action are not satisfied. For example, if the current sensor information does not permit safe forward movement, the autonomous objective cannot bypass that decision simply because it wants ALLBERT to continue forward.

This creates an authority boundary between what ALLBERT wants to accomplish and what the control system currently permits it to do. Autonomous behavior provides direction, while the systems responsible for evaluating current conditions retain the ability to prevent an inappropriate action.

The result is an autonomous control system in which larger behavioral objectives can guide ALLBERT without bypassing the checks that exist between intent and physical movement.

#### FailSafe and Sensor Safety

As ALLBERT became dependent on sensor information for autonomous movement, I needed a way to ensure that movement decisions were based on trustworthy data. A failed sensor reading should not be interpreted as permission to move. If the system cannot determine whether a direction is safe, it should not guess.

This led to the development of ALLBERT's `FailSafe` system. In addition to the environmental state reported by a sensor, the system maintains information about whether the sensor itself is currently producing trustworthy data. These represent two different conditions: a sensor reporting that a direction is blocked is valid environmental information, while a sensor failing to produce a valid reading represents a problem with the sensing system itself.

If a sensor operation returns invalid data such as `None` or encounters an exception, the corresponding sensor can be marked unhealthy. Movement logic can then prevent that unknown condition from being treated as a clear path. A direction can therefore be considered available for movement only when the system has a valid, trustworthy sensor reading.

I also use decorators to provide persistent protection around operations that require error and state checking. Rather than relying on each individual sensor function to independently implement the same protective behavior, a sensor-safety decorator can wrap the operation, evaluate whether it completed successfully, and update the sensor's health state.

This creates a consistent boundary around sensor operations and supports one of the primary safety principles behind ALLBERT: uncertainty should not automatically become permission.

The FailSafe system exists because software errors in robotics can produce physical consequences. A missing or invalid sensor value is not simply incorrect program data; if handled incorrectly, it could cause ALLBERT to move into an obstacle. By separating sensor health from sensor readings and requiring trustworthy information for movement decisions, the control system avoids relying on guesswork when interacting with the physical environment.

#### Raspberry Pi and BeagleBone Black Communication

Once I decided to divide ALLBERT's computing responsibilities between two computers, I needed a controlled way for those systems to communicate without either subsystem taking ownership of the other's responsibilities.

Communication between the two systems is designed around an API. The Raspberry Pi does not need to know which individual GPIO pins must change state or how PWM must be configured to produce a particular movement. Instead, it can communicate the requested action to the BeagleBone Black through a defined interface.

For example, the Raspberry Pi can request forward movement rather than directly instructing the BeagleBone Black to manipulate individual motor-control pins. The BeagleBone Black can then process that request through ALLBERT's control system and translate an authorized movement into the appropriate low-level hardware operations.

This preserves abstraction between the two computers. If the physical motor-control implementation changes in the future, the Raspberry Pi does not necessarily need to change as long as the communication interface remains consistent.

The API also establishes a clear boundary around what one subsystem is allowed to request from another. Rather than accepting arbitrary hardware instructions, the interface defines the operations that are available and the information that can be exchanged. This creates a controlled contract between the Raspberry Pi and BeagleBone Black.

This design follows the same authority model used throughout ALLBERT. The Raspberry Pi can communicate intent, but it does not take ownership of the BeagleBone Black's hardware responsibilities. Each subsystem retains authority over its own role while communicating through a defined interface.

#### Web Dashboard

The original motivation for ALLBERT's web dashboard was simple: I wanted a way to control the robot from a screen. I had seen examples of machines and robots being controlled through digital interfaces and became interested in whether I could create something similar myself. Rather than relying only on a traditional physical remote control, I wanted to be able to press a button on a webpage and cause ALLBERT to physically move forward, backward, left, or right.

The dashboard provides a human-facing interface for requesting actions without requiring the user to interact directly with ALLBERT's underlying hardware-control system. A movement requested through the dashboard can enter the same control architecture used by the rest of the robot rather than the webpage directly manipulating motors or GPIO.

This preserves the boundaries established elsewhere in ALLBERT's architecture. The dashboard is responsible for presenting controls and communicating user intent, while the underlying control system remains responsible for determining how an accepted request is carried out.

Developing the dashboard also introduced another advantage that was not part of my original motivation for choosing a web interface: cross-platform accessibility. Because the interface is based on standard web technologies, a device with a compatible web browser can potentially access the dashboard without requiring me to develop a separate native application for each operating system or device type. The dashboard can also be served within a local network; being web-based does not require ALLBERT's controls to be exposed to the public Internet.

What began as a desire to control my robot from a webpage therefore developed into a practical human-machine interface that complements ALLBERT's autonomous capabilities while maintaining the modular structure of the rest of the system.

![ALLBERT Web Dashboard](images/dashboard/dashboard_manual_control.jpg)

#### Logging and Diagnostics

As ALLBERT became divided into multiple software layers and subsystems, I wanted a way to understand not only what the robot physically did, but why the software produced that behavior. Observing the robot can reveal that something went wrong, but physical behavior alone does not necessarily identify which part of the system caused it.

For example, ALLBERT might turn toward a direction that is physically blocked. From observation, I can determine that the resulting movement was incorrect, but I also need to know what information the software had when it made that decision. Recording the sensor states, decision made by the logic layer, FailSafe information, and movement ultimately executed by the hardware layer allows the software's understanding of the environment to be compared with the physical environment I observed.

This provides traceability through the control system. If a sensor reports that the left side is clear and the decision logic consequently selects a left turn, the decision may be logically correct for the information it received even though the physical result is wrong. The recorded information helps narrow the investigation toward the sensor or interpretation of its data rather than immediately assuming that the decision algorithm failed.

I also wanted diagnostic information to identify the subsystem that generated it. Separating logging between areas such as communication, decision logic, FailSafe behavior, and low-level hardware control makes the output more meaningful and reduces the amount of unrelated information that must be investigated when troubleshooting a problem.

Structured logging provides additional capabilities beyond temporary `print()` statements. Log records can be associated with named loggers and severity levels such as `DEBUG`, `INFO`, `WARNING`, and `ERROR`, allowing diagnostic information to be categorized and filtered according to its purpose. This makes the logging system useful for both observing normal program behavior and investigating failures.

Logging therefore serves as an observability tool for ALLBERT. The goal is not simply to report that an error occurred, but to provide enough information to trace the robot's behavior through its subsystems, isolate where unexpected behavior originated, and reduce the time required to diagnose problems.

**Autonomous Patrol Execution Logs**

![ALLBERT Autonomous Patrol Logs](images/diagnostics/autonomous_patrol_logs.jpg)

*ALLBERT's structured logging system displaying sensor-based decisions, movement commands, and autonomous patrol execution.*

## Software Dependencies

ALLBERT utilizes several external Python libraries to support hardware control, network communication, web-based interaction, and secure configuration management.

| Library | Platform | Purpose |
|---|---|---|
| Flask | Raspberry Pi / BeagleBone Black | Web application, REST API, and inter-device communication |
| Requests | Raspberry Pi | HTTP communication with the BeagleBone Black |
| Python-dotenv | Raspberry Pi | Environment variable management and separation of sensitive credentials from source code |
| Adafruit-BBIO | BeagleBone Black | GPIO -based obstacle sensor monitoring and PWM-based motor control |

ALLBERT also utilizes Python's standard library for system operations, timing, logging, and software control logic.

## Repository Purpose and Security

ALLBERT is a personal robotics engineering project. This repository is provided for educational and professional portfolio demonstration purposes.

Network configuration, authentication credentials, secret keys, and private deployment settings are intentionally excluded.

This repository showcases ALLBERT's hardware integration, software architecture, autonomous navigation, safety mechanisms, and engineering design decisions. It does not provide public access to the physical robot or its control systems.





