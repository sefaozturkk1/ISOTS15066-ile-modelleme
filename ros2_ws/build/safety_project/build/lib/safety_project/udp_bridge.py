import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import socket

class UDPBridge(Node):
    def __init__(self):
        super().__init__('udp_bridge')
        self.pub = self.create_publisher(Float32, '/lidar/min_distance', 10)
        
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind(('0.0.0.0', 5005))
        self.sock.settimeout(0.1) 
        
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.get_logger().info("✅ Webots'tan Lazer verisi bekleniyor (Port 5005)...")

    def timer_callback(self):
        try:
            data, _ = self.sock.recvfrom(1024)
            min_dist = float(data.decode('utf-8'))
            
            msg = Float32()
            msg.data = min_dist
            self.pub.publish(msg)
        except Exception:
            pass

def main(args=None):
    rclpy.init(args=args)
    node = UDPBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
