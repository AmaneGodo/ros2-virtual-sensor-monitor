from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'ros2_virtual_sensor_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='amane',
    maintainer_email='amane@todo.todo',
    description='ROS2 virtual sensor monitor project',
    license='TODO: License declaration',
    extras_require={
        'test': ['pytest'],
    },
    entry_points={
        'console_scripts': [
            'imu_publisher = ros2_virtual_sensor_monitor.imu_publisher:main',
            'gps_publisher = ros2_virtual_sensor_monitor.gps_publisher:main',
            'sensor_monitor = ros2_virtual_sensor_monitor.sensor_monitor:main'
        ],
    },
)
