import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

import math


class GoalNavigation(Node):

    def __init__(self):
        super().__init__('goal_navigation_node')

        # Goal coordinates
        self.goal_x = 8.0
        self.goal_y = 10.0

        # Publisher
        self.publisher_ = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        # Subscriber
        self.subscription = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )

    def pose_callback(self, msg):

        # Current turtle position
        x = msg.x
        y = msg.y
        theta = msg.theta

        # Distance calculation
        distance = math.sqrt(
            (self.goal_x - x) ** 2 +
            (self.goal_y - y) ** 2
        )

        # Angle toward goal
        angle_to_goal = math.atan2(
            self.goal_y - y,
            self.goal_x - x
        )

        # Angle error
        angle_error = angle_to_goal - theta

        # Velocity message
        vel_msg = Twist()

        # Stop condition
        if distance < 0.1:

            vel_msg.linear.x = 0.0
            vel_msg.angular.z = 0.0

            self.get_logger().info("Goal Reached!")

        else:

            # Proportional controller
            vel_msg.linear.x = 0.5 * distance
            vel_msg.angular.z = 2.0 * angle_error

        # Publish command
        self.publisher_.publish(vel_msg)


def main(args=None):

    rclpy.init(args=args)

    node = GoalNavigation()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()