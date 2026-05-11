import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from enum import Enum

class SafetyState(Enum):
    GREEN = 0
    YELLOW = 1
    RED = 2

class SafetyControllerDFA(Node):
    def __init__(self):
        super().__init__('safety_controller_dfa')
        self.current_state = SafetyState.GREEN
        self.subscription = self.create_subscription(Float32, '/lidar/min_distance', self.distance_callback, 10)
        self.publisher = self.create_publisher(Float32, '/ur5/speed_limit', 10)
        self.get_logger().info("ISO 15066 DFA Kontrolcusu Baslatildi. Sensor verisi bekleniyor...")

    def distance_callback(self, msg):
        distance = msg.data
        previous_state = self.current_state
        if distance <= 1.0:
            self.current_state = SafetyState.RED
        elif 1.0 < distance <= 2.5:
            self.current_state = SafetyState.YELLOW
        else:
            self.current_state = SafetyState.GREEN
        if self.current_state != previous_state:
            self.get_logger().info(f'DURUM DEGISTI: {previous_state.name} -> {self.current_state.name} | Sensor: {distance:.2f}m')
        self.execute_state_action()

    def execute_state_action(self):
        speed_msg = Float32()
        if self.current_state == SafetyState.GREEN:
            speed_msg.data = 1.0
        elif self.current_state == SafetyState.YELLOW:
            speed_msg.data = 0.5
        elif self.current_state == SafetyState.RED:
            speed_msg.data = 0.0
        self.publisher.publish(speed_msg)

def main(args=None):
    rclpy.init(args=args)
    node = SafetyControllerDFA()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
