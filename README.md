# ROS2 Virtual Sensor Monitor
## Overview
This project is a beginner-level ROS2 Python application that simulates a multi-node sensor system. It includes virtual IMU and GPS publishers and a subscriber node that monitors and aggregates sensor data in real time.

The goal of this project is to demonstrate fundamental ROS2 concepts including nodes, topics, publishers, subscribers, timers, and launch files.

## Features
- ROS2 Python nodes using rclpy
- Simulated IMU and GPS sensor data
- Multi-topic subscription
- Real-time sensor monitoring
- Launch file to run multiple nodes simultaneously

## Nodes
### imu_publisher
Publishes simulated IMU data to:
    '/imu/data (sensor_msgs/msg/Imu)'

### gps_publisher
Publishes simulated GPS data to:
    '/gps/fix (sensor_msgs/msg/NavSatFix)'

### sensor_monitor
Subscribes to both topics and prints a combined sensor status.

## Topics
| Topic        | Message Type              |
|--------------|---------------------------|
| /imu/data    | sensor_msgs/msg/Imu       |
| /gps/fix     | sensor_msgs/msg/NavSatFix |

## How to Build
```bash
cd ros2_ws
colcon build
source install/setup.bash
```

## How to Run
```bash
ros2 launch ros2_virtual_sensor_monitor sensor_monitor.launch.py
```

## Example Output
The sensor_monitor node prints real-time sensor data including:
- IMU linear acceleration (x, y, z)
- IMU angular velocity (x, y, z)
- GPS latitude, longitude, and altitude

Example:
--- Sensor Status ---
IMU Accel:  x=0.34, 
            y=-0.83, 
            z=-0.94

IMU Gyro:   x=0.48, 
            y=0.37, 
            z=-0.50

GPS:        lat=35.000224, 
            lon=-77.999739, 
            alt=99.14
----------------------

## What I Learned
- How ROS2 nodes communicate using topics
- How to create publishers and subscribers in Python (rclpy)
- How to use standard ROS2 message types (Imu, NavSatFix)
- How to structure a ROS2 Python package
- How to launch multiple nodes using a launch file
- How ROS2 handles real-time data through callbacks and timers