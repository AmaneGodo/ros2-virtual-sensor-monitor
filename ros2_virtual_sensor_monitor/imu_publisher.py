import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
import random

class ImuPublisher(Node):
    def __init__(self):
        super().__init__('imu_publisher')

        # Create a publisher that publishes IMU messages on /imu/data
        self.publisher_ = self.create_publisher(Imu, '/imu/data', 10)

        # Timer: publish data every 0.1 seconds (10 Hz)
        self.timer = self.create_timer(0.1, self.publish_imu_data)

    def publish_imu_data(self):
        msg = Imu()

        # simulated IMU data (random numbers for now)
        msg.linear_acceleration.x = random.uniform(-1.0, 1.0)
        msg.linear_acceleration.y = random.uniform(-1.0, 1.0)
        msg.linear_acceleration.z = random.uniform(-1.0, 1.0)

        msg.angular_velocity.x = random.uniform(-0.5, 0.5)
        msg.angular_velocity.y = random.uniform(-0.5, 0.5)
        msg.angular_velocity.z = random.uniform(-0.5, 0.5)

        self.publisher_.publish(msg)
        # self.get_logger().info(f"Publishing IMU data: {msg.linear_acceleration}")

def main(args = None):
    rclpy.init(args = args)
    node = ImuPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()

