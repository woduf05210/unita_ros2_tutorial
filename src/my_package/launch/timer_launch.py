from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_package',
            executable='timer_node',
            name='timer_node',
            output='screen',
        ),
    ])