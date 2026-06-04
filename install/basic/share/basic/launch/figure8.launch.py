from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # 启动 turtlesim 仿真器节点
    turtlesim_node = Node(
        package='turtlesim',
        executable='turtlesim_node',
        name='turtlesim',
        output='screen',
    )

    # 定位 YAML 配置文件
    figure8_config = PathJoinSubstitution(
        [FindPackageShare('basic'), 'config', 'figure8_config.yaml']
    )

    # 启动 8 字形运动控制节点，从 YAML 文件中加载参数
    figure8_node = Node(
        package='basic',
        executable='figure8_node',
        name='figure8_node',
        output='screen',
        parameters=[figure8_config],
    )

    return LaunchDescription([
        turtlesim_node,
        figure8_node,
    ])
