#!/usr/bin/env python
import json
import socket
import rospy
from nav_msgs.msg import Odometry

HOST_IP = "127.0.0.1"
UDP_PORT = 5005
ROS1_TOPIC = "/vins_estimator/odometry"  # Change to your ROS 1 topic

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def odom_callback(msg):
    payload = {
        "sec": msg.header.stamp.secs,
        "nanosec": msg.header.stamp.nsecs,
        "frame_id": msg.header.frame_id,
        "child_frame_id": msg.child_frame_id,
        "pos": [msg.pose.pose.position.x, msg.pose.pose.position.y, msg.pose.pose.position.z],
        "ori": [msg.pose.pose.orientation.x, msg.pose.pose.orientation.y, msg.pose.pose.orientation.z, msg.pose.pose.orientation.w],
        "pose_cov": list(msg.pose.covariance),
        "lin": [msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z],
        "ang": [msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z],
        "twist_cov": list(msg.twist.covariance),
    }
    sock.sendto(json.dumps(payload).encode("utf-8"), (HOST_IP, UDP_PORT))

if __name__ == "__main__":
    rospy.init_node("ros1_odom_udp_sender", anonymous=True)
    rospy.Subscriber(ROS1_TOPIC, Odometry, odom_callback, queue_size=10)
    rospy.loginfo("Relaying %s -> UDP {HOST_IP}:{UDP_PORT}" % (ROS1_TOPIC, HOST_IP, UDP_PORT))
    rospy.spin()

