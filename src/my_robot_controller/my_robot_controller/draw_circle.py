#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class DrawCircleNode(Node):
    def __init__(self):
        super().__init__("draw_circle")
        self.cmd_vel_pub_ = self.create_publisher(Twist, "turtle1/cmd_vel", 10)
        self._timer = self.create_timer(1.0, self.send_velocity_command)
        self.get_logger().info("Draw circle node has been started")

    def send_velocity_command(self):
        msg = Twist()
        linear_x = 3.0
        angular_z = 1.5

        msg.linear.x = linear_x
        msg.angular.z = angular_z
        self.cmd_vel_pub_.publish(msg)
        self.get_logger().info(f"Published velocity command: linear_x={linear_x}, angular_z={angular_z}") 

def main(args=None):
    rclpy.init(args=args)
    node = DrawCircleNode()
    rclpy.spin(node)
    rclpy.shutdown()