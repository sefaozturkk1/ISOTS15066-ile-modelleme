from controller import Robot
import socket

robot = Robot()
timestep = int(robot.getBasicTimeStep())

lidar = robot.getDevice('lidar')
lidar.enable(timestep)
lidar.enablePointCloud()

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
ubuntu_ip = '172.18.61.86'
port = 5005

print("🚀 Sensör verisi Ubuntu'ya gönderiliyor...")

while robot.step(timestep) != -1:
    ranges = lidar.getRangeImage()
    if ranges:
        valid = [r for r in ranges if r > 0.0 and r != float('inf')]
        if valid:
            min_dist = min(valid)
            sock.sendto(str(min_dist).encode('utf-8'), (ubuntu_ip, port))