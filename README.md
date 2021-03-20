# ROS Sensor Fusion

[![Python](https://img.shields.io/badge/python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Extended Kalman Filter (EKF) sensor fusion for mobile robot localization. Fuses IMU odometry with GPS and LiDAR pose estimates into a unified state estimate.

## Features

- 6-DOF robot state (x, y, theta, vx, vy, omega)
- IMU propagation model with process noise
- GPS and LiDAR measurement updates
- Covariance tracking and innovation gating
- Synthetic sensor data generator for testing

## Quick start

```bash
pip install -r requirements.txt
make demo
```

## Architecture

```mermaid
flowchart LR
    IMU[IMU Odometry] --> EKF[Extended Kalman Filter]
    GPS[GPS Fix] --> EKF
    LiDAR[LiDAR Pose] --> EKF
    EKF --> State[Pose Estimate]
```

## Usage

```bash
python -m fusion run --steps 100 --noise 0.1
python -m fusion plot --output trajectory.png
```

## License

MIT — see [LICENSE](LICENSE).
