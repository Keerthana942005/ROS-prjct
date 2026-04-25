import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge
from ultralytics import YOLO
import json

class YoloDetectorNode(Node):

    def __init__(self):
        super().__init__('yolo_detector')

        self.subscription = self.create_subscription(
            Image,
            'camera_frame',
            self.callback,
            10
        )

        self.annotated_pub = self.create_publisher(Image, 'yolo_annotated', 10)
        self.det_pub = self.create_publisher(String, 'yolo_detections', 10)

        self.br = CvBridge()
        self.model = YOLO("yolov8n.pt")

        self.get_logger().info("YOLO Detector Node Started")

    def callback(self, msg):
        frame = self.br.imgmsg_to_cv2(msg, "bgr8")
        results = self.model(frame)
        annotated = results[0].plot()

        annotated_msg = self.br.cv2_to_imgmsg(annotated, encoding="bgr8")
        self.annotated_pub.publish(annotated_msg)

        detections = []
        for box in results[0].boxes:
            cls = int(box.cls[0])
            name = results[0].names[cls]
            conf = float(box.conf[0])
            detections.append({"class": name, "confidence": conf})

        self.det_pub.publish(String(data=json.dumps(detections)))

def main(args=None):
    rclpy.init(args=args)
    node = YoloDetectorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
