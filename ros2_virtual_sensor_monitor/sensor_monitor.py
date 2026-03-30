import rclpy
from rclpy.node import Node 
from sensor_msgs.msg import Imu, NavSatFix

class SensorMonitor(Node):
    def __init__(self):
        super().__init__('sensor_monitor')

        # Subscriber
        self.imu = self.create_subscription(Imu, '/imu/data', self.imu_callback, 10)

        self.gps = self.create_subscription(NavSatFix, '/gps/data', self.gps_callback, 10)

        # store latest messages
        self.latest_imu = None
        self.latest_gps = None

        # timer to print summary every 1 sec
        self.timer = self.create_timer(1.0, self.print_status)

    def imu_callback(self, msg):
        self.latest_imu = msg

    def gps_callback(self, msg):
        self.latest_gps = msg

    def print_status(self):
        if self.latest_imu is None or self.latest_gps is None:
            self.get_logger().info("Waiting for sensor data...")
            return 

        imu = self.latest_imu
        gps = self.latest_gps

        self.get_logger().info(
            f"""
            --- Sensor Status ---
            IMU Accel:  x={imu.linear_acceleration.x:.2f}, 
                        y={imu.linear_acceleration.y:.2f}, 
                        z={imu.linear_acceleration.z:.2f}

            IMU Gyro:   x={imu.angular_velocity.x:.2f}, 
                        y={imu.angular_velocity.y:.2f}, 
                        z={imu.angular_velocity.z:.2f}

            GPS:        lat={gps.latitude:.6f}, 
                        lon={gps.longitude:.6f}, 
                        alt={gps.altitude:.2f}
            ----------------------
            """
            ) 

def main(args=None):
    rclpy.init(args=args)
    node = SensorMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()