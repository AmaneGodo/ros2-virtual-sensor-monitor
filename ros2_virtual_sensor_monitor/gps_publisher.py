import rclpy
from rclpy.node import Node
from sensor_msgs.msg import NavSatFix
import random
from builtin_interfaces.msg import Time 

class GpsPublisher(Node):
    def __init__(self):
        super().__init__('gps_publisher')

        # Publisher sending NavSatFix messages on /gps/fix
        self.publisher_ = self.create_publisher(NavSatFix, '/gps/data', 10)

        # Timer: publish data every 0.5 second (2 Hz)
        self.timer = self.create_timer(0.5, self.publish_gps_data)

    def publish_gps_data(self):
        msg = NavSatFix()

        # Header required
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "gps_link"

        # fake GPS data (roughly around some lat/lon)
        msg.latitude = 35.0 + random.uniform(-0.0005, 0.0005)
        msg.longitude = -78.0 + random.uniform(-0.0005, 0.0005)
        msg.altitude = 100.0 + random.uniform(-1.0, 1.0)

        # status and covariance are left default for now
        self.publisher_.publish(msg)
        # self.get_logger().info(
        #     f"Publishing GPS fix: lat={msg.latitude:.6f}, lon={msg.longitude:.6f}, alt={msg.altitude:.2f}"
        # )

def main(args = None):
    rclpy.init(args = args)
    node = GpsPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()

