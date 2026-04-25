from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([

        Node(
            package='yolo_bridge',
            executable='camera_node',
            name='camera_node',
            output='screen'
        ),

        Node(
            package='yolo_bridge',
            executable='yolo_detector',
            name='yolo_detector',
            output='screen'
        ),
    ])
