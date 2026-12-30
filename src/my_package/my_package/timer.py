import rclpy
from rclpy.node import Node


def main():
    rclpy.init()
    node = Node('timer_node')

    # 1.0초마다 로그 출력을 무한 반복
    node.create_timer(1.0, lambda: node.get_logger().info('Timer 실행!'))

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()