from std_msgs.msg import Float32
import rclpy
from rclpy.node import Node

class PIDControllerNode(Node):
    def __init__(self):
        super().__init__('auv_pid_node')
        
        # Publisher for vertical thruster command
        self.thrust_pub = self.create_publisher(Float32, '/heave_thrust_cmd', 10)
        
        # Timer to periodically run PID loop (20 Hz)
        self.timer = self.create_timer(0.05, self.pid_loop)

        # Initialize dummy variables for testing
        self.current_depth = 0.0
        self.setpoint = 1.0
def pid_loop(self):
    # Simple proportional control for testing
    error = self.setpoint - self.current_depth
    thrust_cmd = error * 10.0  # Kp=10 for now
    # Clamp thrust
    thrust_cmd = max(min(thrust_cmd, 100.0), -100.0)
    
    # Publish the thrust command
    msg = Float32()
    msg.data = thrust_cmd
    self.thrust_pub.publish(msg)
    
    # Optional: print for debugging
    self.get_logger().info(f"PID output: {thrust_cmd}")

