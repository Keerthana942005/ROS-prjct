from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([

        Node(
            package='arduino_bridge',
            executable='reader_node',
            name='reader_node',
            output='screen'
        ),

        Node(
            package='arduino_bridge',
            executable='hazard_detector',
            name='hazard_detector',
            output='screen'
        ),
    ])
