#!/usr/bin/env python3
import json
import socket
import threading
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry

UDP_IP = "127.0.0.1"
UDP_PORT = 5005
ROS2_TOPIC = "/odom"  # Output topic on your ROS 2 host

class UdpToRos2Odom(Node):
    def __init__(self):
        super().__init__("udp_to_ros2_odom")
        self.pub = self.create_publisher(Odometry, ROS2_TOPIC, 10)
        self.native_ros2_active = False

        # Check every 1.0s if another ROS 2 node is already publishing to ROS2_TOPIC
        self.create_timer(1.0, self.check_native_publishers)

        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((UDP_IP, UDP_PORT))

        thread = threading.Thread(target=self.listen_udp, daemon=True)
        thread.start()
        self.get_logger().info(f"Listening on UDP {UDP_IP}:{UDP_PORT} -> {ROS2_TOPIC}")

    def check_native_publishers(self):
        # Count publishers on ROS2_TOPIC excluding this relay node itself
        total_pubs = self.count_publishers(ROS2_TOPIC)
        has_external_pub = total_pubs > 1

        if has_external_pub and not self.native_ros2_active:
            self.get_logger().info(f"Native ROS 2 publisher detected on {ROS2_TOPIC}. Bypassing UDP relay.")
        elif not has_external_pub and self.native_ros2_active:
            self.get_logger().info(f"Native ROS 2 publisher gone. Resuming UDP relay on {ROS2_TOPIC}.")

        self.native_ros2_active = has_external_pub

    def listen_udp(self):
        while rclpy.ok():
            try:
                data, _ = self.sock.recvfrom(4096)
                if self.native_ros2_active:
                    continue  # Drop UDP packet if native ROS 2 odometry is present

                d = json.loads(data.decode("utf-8"))
                msg = Odometry()
                msg.header.stamp.sec = int(d["sec"])
                msg.header.stamp.nanosec = int(d["nanosec"])
                msg.header.frame_id = d["frame_id"]
                msg.child_frame_id = d["child_frame_id"]

                msg.pose.pose.position.x, msg.pose.pose.position.y, msg.pose.pose.position.z = d["pos"]
                msg.pose.pose.orientation.x, msg.pose.pose.orientation.y, msg.pose.pose.orientation.z, msg.pose.pose.orientation.w = d["ori"]
                msg.pose.covariance = d["pose_cov"]

                msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z = d["lin"]
                msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z = d["ang"]
                msg.twist.covariance = d["twist_cov"]

                self.pub.publish(msg)
            except Exception as e:
                self.get_logger().warn(f"UDP parse error: {e}")

def main():
    rclpy.init()
    node = UdpToRos2Odom()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.sock.close()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()

