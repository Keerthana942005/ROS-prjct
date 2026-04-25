import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool

class HazardDetector(Node):

    def __init__(self):
        super().__init__('hazard_detector')

        self.threshold = 10.0

        self.subscription = self.create_subscription(
            Float32,
            'distance',
            self.distance_callback,
            10)

        self.publisher_ = self.create_publisher(Bool, 'hazard_alert', 10)

        self.get_logger().info("Hazard Detector Node Started")

    def distance_callback(self, msg):
        distance = msg.data
        hazard = (distance > 0 and distance < self.threshold)

        alert = Bool()
        alert.data = hazard
        self.publisher_.publish(alert)

        if hazard:
            self.get_logger().warn(f"HAZARD! Distance = {distance} cm")
        else:
            self.get_logger().info(f"Safe: {distance} cm")

def main(args=None):
    rclpy.init(args=args)
    node = HazardDetector()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
