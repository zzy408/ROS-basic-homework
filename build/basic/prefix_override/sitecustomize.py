import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/zhuziyuan/learn/ROS2_for_learning/ros2_learning/homework/basic/install/basic'
