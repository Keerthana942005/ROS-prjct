import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import serial
import time

class ArduinoReader(Node):

    def __init__(self):
        super().__init__('arduino_reader')

        self.publisher_ = self.create_publisher(Float32, 'distance', 10)
        self.get_logger().info("Arduino Reader Node Started")

        self.ser = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
        time.sleep(2)

        self.timer = self.create_timer(0.1, self.read_and_publish)

    def read_and_publish(self):
        try:
            line = self.ser.readline().decode().strip()
            if line:
                distance = float(line)
                msg = Float32()
                msg.data = distance
                self.publisher_.publish(msg)
                self.get_logger().info(f"Distance: {distance} cm")
        except Exception as e:
            self.get_logger().error(f"Serial read error: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = ArduinoReader()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
