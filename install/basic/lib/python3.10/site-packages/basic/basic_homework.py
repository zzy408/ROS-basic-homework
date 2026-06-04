#!/usr/bin/env python3
"""
控制乌龟做 8 字形运动：
先朝一个方向画一个完整的圆，然后反方向画另一个完整的圆，形成 8 字形轨迹。

所有固定参数从 YAML 配置文件（figure8_config.yaml）中读取。
"""

import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class Figure8Node(Node):
    """控制 turtlesim 乌龟画出 8 字形轨迹的 ROS2 节点。"""

    def __init__(self):
        super().__init__('figure8_node')

        # ---------- 声明参数（默认值，运行时会从 YAML 文件中加载覆盖） ----------
        self.declare_parameter('linear_velocity', 1.0)
        self.declare_parameter('angular_velocity', 1.0)
        self.declare_parameter('loop_rate', 10.0)

        # ---------- 读取参数 ----------
        self.linear_velocity = (
            self.get_parameter('linear_velocity')
            .get_parameter_value()
            .double_value
        )
        self.angular_velocity = (
            self.get_parameter('angular_velocity')
            .get_parameter_value()
            .double_value
        )
        self.loop_rate_hz = (
            self.get_parameter('loop_rate')
            .get_parameter_value()
            .double_value
        )

        # 计算完成一个完整圆所需的时间: T = 2π / |ω|
        self.circle_duration = (
            2.0 * math.pi / abs(self.angular_velocity)
        )

        # ---------- 创建发布者 ----------
        self.cmd_vel_pub = self.create_publisher(
            Twist, '/turtle1/cmd_vel', 10
        )

        # ---------- 定时器 ----------
        self.timer = self.create_timer(
            1.0 / self.loop_rate_hz, self.timer_callback
        )

        # ---------- 状态变量 ----------
        self.start_time = self.get_clock().now()
        self.phase = 0  # 0: 第一个圆（正向角速度）, 1: 第二个圆（反向角速度）, 2: 结束

        self.get_logger().info(
            f'8 字形节点启动！'
            f'线速度={self.linear_velocity:.2f} m/s, '
            f'角速度大小={self.angular_velocity:.2f} rad/s, '
            f'每个圆耗时={self.circle_duration:.2f} s'
        )

    def timer_callback(self):
        """定时器回调：根据当前阶段发布相应的速度指令。"""
        elapsed = (self.get_clock().now() - self.start_time).nanoseconds * 1e-9

        twist = Twist()

        if self.phase == 0:
            # 第一个圆：正向角速度（左转画圆）
            if elapsed < self.circle_duration:
                twist.linear.x = self.linear_velocity
                twist.angular.z = self.angular_velocity
            else:
                # 第一个圆完成，切换到第二个圆
                self.get_logger().info('第一个圆完成，开始反向画第二个圆')
                self.phase = 1
                self.start_time = self.get_clock().now()
                twist.linear.x = self.linear_velocity
                twist.angular.z = -self.angular_velocity
                self.cmd_vel_pub.publish(twist)
                return

        elif self.phase == 1:
            # 第二个圆：反向角速度（右转画圆）
            if elapsed < self.circle_duration:
                twist.linear.x = self.linear_velocity
                twist.angular.z = -self.angular_velocity
            else:
                # 第二个圆完成，停止乌龟
                self.get_logger().info('第二个圆完成，8 字形轨迹结束！')
                self.phase = 2
                # 发送零速度停止乌龟
                self.cmd_vel_pub.publish(Twist())
                self.timer.cancel()
                return

        elif self.phase == 2:
            # 已结束，不再发布
            return

        self.cmd_vel_pub.publish(twist)


def main(args=None):
    rclpy.init(args=args)
    node = Figure8Node()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('用户中断')
    finally:
        # 停止乌龟
        node.cmd_vel_pub.publish(Twist())
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
