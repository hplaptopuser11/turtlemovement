#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
from turtlesim.srv import TeleportAbsolute, SetPen
import threading

#alohida threadlar har bir turtle uchun
class DigitTurtle(threading.Thread):
    def __init__(self, name, digit, start_x=None):
        threading.Thread.__init__(self)
        self.name = name
        self.digit = digit
        self.start_x = start_x
        self.pub = rospy.Publisher(f'/{name}/cmd_vel', Twist, queue_size=10)
        
        
        rospy.wait_for_service(f'/{name}/set_pen')
        self.set_pen = rospy.ServiceProxy(f'/{name}/set_pen', SetPen)
        self.teleport = rospy.ServiceProxy(f'/{name}/teleport_absolute', TeleportAbsolute)
        
#harakatlanishi uchun kerak bo'ladigan funksiyalar
    def move(self, lin_x, ang_z, duration):
        msg = Twist()
        msg.linear.x = lin_x
        msg.angular.z = ang_z
        end_time = rospy.get_time() + duration
        while rospy.get_time() < end_time and not rospy.is_shutdown():
            self.pub.publish(msg)
            rospy.sleep(0.05)
        self.pub.publish(Twist())

    def run(self):

        if self.name == "turtle1":
            self.set_pen(0, 0, 0, 0, 1)
            self.teleport(2.0, 4.5, 1.57)
            self.set_pen(255, 255, 255, 3, 0)
        
        rospy.sleep(1.0)

#har bir o'rindagi raqamlar uchun alohida logika
        if self.digit == "1":
            for _ in range(2):
                self.move(1, 0, 1.0)
                self.move(0.8, 1.57, 2.0)
        elif self.digit == "2":
            self.move(0, 1.57, 1.0)
            self.move(0.5, 0, 1.0)
            self.move(0, 1.57, 1.0)
            self.move(0, 1.57, 1.0)
            self.move(0.5, 0, 1.0)
            self.move(0.5, 0, 1.0)
            self.move(0, 1.57, 1.0)
            self.move(0, 1.57, 1.0)
            self.move(0.5, 0, 1.0)
            self.move(0, -1.57, 1.0)
            self.teleport(4.0, 6, 1.57)
            self.move(0, 2.57, 1.0)
            self.move(0.9, 0, 1.0)
        elif self.digit == "3":
            for _ in range(2):
                self.move(0.8, 1.57, 2.0)
            for _ in range(2):
                self.move(-0.8, 1.57, 2.0)

        elif self.digit == "4":
           for _ in range(2):
                self.move(1, 0, 1.0)
                self.move(0.8, 1.57, 2.0)

        self.set_pen(0, 0, 0, 0, 1)
        self.teleport(0, 0, 0) 
        

def main():
    rospy.init_node('turtle_digit_node')
    

    rospy.loginfo("Wait for the magic come to the stage 🤩🤩🤩")
    

    rospy.wait_for_service('/turtle1/set_pen')
    rospy.wait_for_service('/spawn')

    turtles = [
        DigitTurtle("turtle1", "1"),
        DigitTurtle("turtle2", "2"),
        DigitTurtle("turtle3", "3"),
        DigitTurtle("turtle4", "4")
    ]

    for t in turtles:
        t.start()
    for t in turtles:
        t.join()
if __name__ == '__main__':
    main()
