import rclpy
from rclpy.node import Node

from sensor_msgs.msg import LaserScan

from geometry_msgs.msg import Twist


MAX_RANGE = 0.15


class ObstacleAvoider(Node):
    def __init__(self):
        super().__init__('obstacle_avoider')

        self.__publisher = self.create_publisher(Twist, 'cmd_vel', 1)

        self.subscription = self.create_subscription(LaserScan, 'scan', self.__scan_sensor_callback, 1)
        self.subscription

    def __scan_sensor_callback(self, message):
        self.__scan_value = message.ranges
        self.get_logger().info('Ranges:')
        min_range = min(self.__scan_value)
        self.get_logger().info('min = "%f"' % min_range)
        indice = self.__scan_value.index(min_range)
        self.get_logger().info('longitud = "%d"' % indice)

        #for i in range(len(self.__scan_value)):
        #    self.get_logger().info('"%f"' % self.__scan_value[i])


def main(args=None):
    rclpy.init(args=args)
    avoider = ObstacleAvoider()
    rclpy.spin(avoider)
    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    avoider.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()