import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
import time


class PIDController(Node):
    def __init__(self):
        super().__init__('auv_pid_node')

        # PID Variables (TO be manaully tuned later)
        self.Kp = 10.0
        self.Ki = 0.1
        self.Kd = 0.05

        self.current_depth = 0.0
        self.target_depth = 0.0
        self.integral = 0.0
        self.last_error = 0.0
        self.last_time = self.get_clock().now()

        self.depth_sub = self.create_subscription(Float64, '/depth', self.depth_callback, 10)
        self.target_depth_sub = self.create_subscription(Float64, '/target_depth', self.target_depth_callback, 10)
        self.thrust_pub = self.create_publisher(Float64, '/heave_thrust_cmd', 10)

        self.timer = self.create_timer(0.1, self.pid_loop)

        self.get_logger().info("PID Controller node initialized and running...")

    def depth_callback(self, msg):
        self.current_depth = msg.data
        self.get_logger().info(f"Depth updated: {msg.data}")  # <-- Added log

    def target_depth_callback(self, msg):
        self.target_depth = msg.data
        self.get_logger().info(f"Target updated: {msg.data}")  # <-- Added log

    def pid_loop(self):
        now = self.get_clock().now()
        dt = (now - self.last_time).nanoseconds / 1e9
        if dt <= 0.0:
            return

        error = self.target_depth - self.current_depth
        self.integral += error * dt
        derivative = (error - self.last_error) / dt

        output = self.Kp * error + self.Ki * self.integral + self.Kd * derivative

        thrust_msg = Float64()
        thrust_msg.data = output
        self.thrust_pub.publish(thrust_msg)

        self.get_logger().info(
            f"PID running | Target={self.target_depth:.2f} | Current={self.current_depth:.2f} | "
            f"Error={error:.2f} | Output={output:.2f}"
        )
        
        self.last_error = error
        self.last_time = now


def main(args=None):
    rclpy.init(args=args)
    node = PIDController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

