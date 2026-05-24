import sys
import rclpy
from rclpy.node import Node
from turtlesim.srv import TeleportAbsolute

class TurtleTeleportClient(Node):
    def __init__(self):
        # ตั้งชื่อ Node ของเรา
        super().__init__('turtle_teleport_client')
        # สร้าง Client เพื่อเชื่อมต่อกับ Service สำหรับวาร์ปเต่า
        self.client = self.create_client(TeleportAbsolute, '/turtle1/teleport_absolute')
        
        # รอจนกว่า Service ของ turtlesim จะเปิดใช้งาน
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('กำลังรอระบบ Turtlesim เปิดใช้งาน...')
        
        self.req = TeleportAbsolute.Request()

    def send_request(self, x, y, theta):
        # กำหนดพิกัดที่ต้องการส่งไป
        self.req.x = float(x)
        self.req.y = float(y)
        self.req.theta = float(theta) # มุมหันของเต่า (เรเดียน)
        
        # ส่งคำสั่งไปแบบ Async (ไม่บล็อกการทำงานหลัก)
        self.future = self.client.call_async(self.req)
        # รอจนกว่าจะได้ผลลัพธ์ตอบกลับ
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)
    client = TurtleTeleportClient()
    
    # ทดสอบสั่งให้เต่าวาร์ปไปที่ x=2.0, y=8.0, หันหน้าตรง (0.0)
    client.get_logger().info('กำลังส่งเต่าไปยังพิกัดใหม่...')
    client.send_request(2.0, 8.0, 0.0)
    client.get_logger().info('เต่าถึงจุดหมายเรียบร้อย!')
    
    client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
