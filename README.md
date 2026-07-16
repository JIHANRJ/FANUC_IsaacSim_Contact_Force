# FANUC CRX Contact Force Feedback in Isaac Sim

This project demonstrates how to read **contact force** from a FANUC CRX robot in **Isaac Sim 6.0.1** and publish it as a ROS 2 topic. Please do note that this is an absolute **bare bones** implementation.

The robot is controlled from **MoveIt**, while Isaac Sim computes the physical contact forces using the built-in Contact Sensor.

![Read Contact Sensor Node](Reference_Images_Video/Read_Contact_Sensor_Node.png)

---

## Environment

- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Isaac Sim 6.0.1
- FANUC ROS Driver
- FANUC CRX-10iA/L (Mock Hardware)

---

## Prerequisites

Before running the project, install the following:

### 1. Isaac Sim 6.0.1

Install **Isaac Sim 6.0.1** on Ubuntu 24.04.

### 2. FANUC ROS Driver

Clone and build the official FANUC ROS Driver:

https://github.com/FANUC-CORPORATION/fanuc_driver.git

Follow the installation instructions provided in the official repository.

---

## Repository Contents

This repository includes the following Isaac Sim stage:

```
CRX10iaL_ROS2_ContactSensor.usd
```

The stage already contains:

- FANUC CRX-10iA/L robot
- ROS2 Joint State Subscriber
- Articulation Controller
- Contact Sensor
- ROS2 Contact Force Publisher

Simply open this USD file in **Isaac Sim 6.0.1** to reproduce the setup.

---

## Running the Demo

### Watch [IsaacSim_Sample_Run.webm](Reference_Images_Video/IsaacSim_Sample_Run.webm) for clearer understanding and output.

### 1. Launch the FANUC MoveIt configuration

```bash
ros2 launch fanuc_moveit_config fanuc_moveit.launch.py robot_model:=crx10ia_l use_mock:=true
```

This launches the mock FANUC controller and publishes the robot joint states.

---

### 2. Open Isaac Sim

Open the supplied stage:

```
CRX10iaL_ROS2_ContactSensor.usd
```

Press **Play**.

The robot inside Isaac Sim should now mirror the robot in RViz.

---

### 3. Monitor the Contact Force

Open a new terminal:

```bash
ros2 topic echo /contact_force
```

Move the robot into the cube.

Isaac Sim will compute the contact force and publish it on:

```
/contact_force
```

Example output:

```text
data: 638.77
---
data: 642.41
---
data: 647.72
---
```

---

## Action Graph

The Action Graph consists of two independent pipelines.

![Action Graph](Reference_Images_Video/Action_Graph.png)

### Robot Synchronization

```text
On Playback Tick
        │
        ▼
ROS2 Subscribe Joint State
        │
        ▼
Articulation Controller
```

This synchronizes the robot motion from ROS 2 into Isaac Sim.

---

### Contact Force Publishing

![Read Contact Sensor Node](Reference_Images_Video/Read_Contact_Sensor_Node.png)

```text
On Playback Tick
        │
        ▼
Read Contact Sensor Node
        │
        ▼
ROS2 Publisher
        │
        ▼
/contact_force
```

The Contact Sensor reads the physical interaction between the robot and the environment, while the ROS2 Publisher publishes the resulting contact force as a ROS 2 topic.

---

## Demonstration

A demonstration video is included in this repository showing:

- Robot synchronization between MoveIt and Isaac Sim
- Contact detection using the Isaac Contact Sensor
- Contact force publishing over ROS 2
- Live `/contact_force` topic output

---

## Future Work

This project serves as the first step towards a FANUC digital twin. Future work includes:

- Six-axis Force/Torque sensor (`geometry_msgs/WrenchStamped`)
- Gripper integration
- Pick-and-place simulation
- FANUC ROBOGUIDE integration
- Physics-based feedback to industrial robot programs
- Virtual sensing for digital twin applications

---

## Acknowledgements

- NVIDIA Isaac Sim
- FANUC ROS Driver
- ROS 2 Jazzy