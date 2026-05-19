# PX4 PID Tuning Challenge

A custom aerial robotics simulation environment built using:

- PX4 SITL
- Gazebo Classic
- MAVSDK Python
- Custom unstable drone dynamics
- Custom landing challenge world

This project is designed to help students learn:

- PID tuning
- Drone stabilization
- PX4 parameter tuning
- MAVSDK integration
- Autonomous flight fundamentals
- Precision landing

---

# Demo

## Simulation Environment

<!-- INSERT WORLD IMAGE/GIF HERE -->
![Alt text](asset/gui.png)
---

## PID Tuner GUI

<!-- INSERT GUI IMAGE HERE -->
![Alt text](asset/environment.gif)

---


# Features

- Custom intentionally unstable PX4 drone
- Custom Gazebo world with:
  - obstacles
  - shelves
  - pallets
  - helipad landing zone
- MAVSDK-based PID tuning GUI
- Manual tuning workflow
- Precision landing challenge
- Easy setup for students

---

# Challenge Objective

Participants must:

1. Stabilize the drone using PID tuning
2. Achieve stable hover
3. Navigate safely in the environment
4. Land on the helipad near the pallet area

---

# Repository Structure

```bash
drone-pid-challenge/
│
├── README.md
├── setup.sh
├── reset_params.sh
│
├── airframes/
│   └── 10016_gazebo-classic_iris
│
├── worlds/
│   └── safe_landing.world
│
├── tools/
│   └── tuner_gui.py


```

---

# Running the Simulation

After installing all required dependencies, make the setup script executable and run it:

```bash
chmod +x setup.sh
./setup.sh
```

Then start the PX4 SITL simulation in one terminal:

```bash
cd PX4-Autopilot
PX4_SITL_WORLD=safe_landing make px4_sitl gazebo-classic
```

In another terminal, start the PID tuner GUI:

```bash
cd tools
python3 tuner_gui.py


# PID Tuning Workflow

In the PID tuner GUI:

1. Connect to the drone
2. Arm the drone
3. Take off
4. Change the PID values as needed
5. Click apply to send the updated values to PX4