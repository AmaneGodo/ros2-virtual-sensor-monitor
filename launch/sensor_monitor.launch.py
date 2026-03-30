from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='ros2_virtual_sensor_monitor',
            executable='imu_publisher',
            name='imu_publisher'
        ),
        Node(
            package='ros2_virtual_sensor_monitor',
            executable='gps_publisher',
            name='gps_publisher'
        ),
        Node(
            package='ros2_virtual_sensor_monitor',
            executable='sensor_monitor',
            name='sensor_monitor'
        ),
    ])