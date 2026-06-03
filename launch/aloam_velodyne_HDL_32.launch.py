from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    pkg_share = FindPackageShare('aloam_velodyne')
    rviz_config = PathJoinSubstitution([pkg_share, 'rviz_cfg', 'aloam_velodyne.rviz'])

    return LaunchDescription([
        DeclareLaunchArgument('rviz', default_value='true', description='Launch rviz'),

        Node(
            package='aloam_velodyne',
            executable='ascanRegistration',
            name='ascanRegistration',
            output='screen',
            parameters=[{
                'scan_line': 32,
                'minimum_range': 0.3,
            }],
        ),
        Node(
            package='aloam_velodyne',
            executable='alaserOdometry',
            name='alaserOdometry',
            output='screen',
            parameters=[{
                'mapping_skip_frame': 1,
            }],
        ),
        Node(
            package='aloam_velodyne',
            executable='alaserMapping',
            name='alaserMapping',
            output='screen',
            parameters=[{
                'mapping_line_resolution': 0.2,
                'mapping_plane_resolution': 0.4,
            }],
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', rviz_config],
            condition=IfCondition(LaunchConfiguration('rviz')),
        ),
    ])
