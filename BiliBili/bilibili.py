#Code to make this turtle nigga move to a coord and rotate

import rclpy
import math
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

#Flag = False

class TurtleNigga(Node):
    def __init__(self):
        super().__init__('turtle_nigga')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.subscriber = self.create_subscription(Pose, '/turtle1/pose', self.wyanig, 10)
        self.timer = self.create_timer(0.1, self.niggamooove)

        self.currentPose = Pose()
        self.LinearError = 0.005
        self.AngularError = 0.005

        self.targetx = 10.0
        self.targety = 1.0
        self.targetO = math.pi/2

        self.positionreached = False
        self.orientationreached = False
        self.Flag = False

    def wyanig(self, pose):
        self.currentPose = pose

    def targetdist(self):
        self.currentx = self.currentPose.x
        self.currenty = self.currentPose.y

        dispx = self.targetx - self.currentx
        dispy = self.targety - self.currenty

        dispf = math.sqrt((dispx ** 2) + (dispy ** 2))

        return dispf

    def targetang(self):
        self.currentx = self.currentPose.x
        self.currenty = self.currentPose.y

        dispx = self.targetx - self.currentx
        dispy = self.targety - self.currenty

        fang = math.atan2(dispy, dispx)
        
        return fang

    def niggamooove(self):
        msg = Twist()

        if self.positionreached == True and self.orientationreached == True:
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            self.publisher.publish(msg)
            self.Flag = True
#            self.get_logger().info("Target Reached")
#            self.get_logger().info("X Coord = " + str(self.currentPose.x))
#            self.get_logger().info("Y Coord = " + str(self.currentPose.y))
#            self.get_logger().info("Theta = " + str(self.currentPose.theta))
            return
        
        elif self.positionreached == False:
            dist = self.targetdist()
            ang = self.targetang() - self.currentPose.theta

            if dist > self.LinearError:
#                msg.linear.x = 3.0
#                msg.angular.z = ang
#                self.publisher.publish(msg)

                if abs(ang) > self.LinearError:
                    if ang > 0:
                        msg.linear.x = 0.0
                        msg.angular.z = 1.0
                    else:
                        msg.linear.x = 0.0
                        msg.angular.z = -1.0
                    self.publisher.publish(msg)
                else:
                    msg.linear.x = min(3.0,dist)
                    msg.angular.z = ang
                    self.publisher.publish(msg)
                    #return
                
            else:
                self.positionreached = True
                msg.linear.x = 0.0
                msg.angular.z = 0.0
                self.publisher.publish(msg)
                self.get_logger().info("Position Reached")
                return
         
        if self.positionreached == True and self.orientationreached == False:
            ang = self.targetO - self.currentPose.theta
            msg.linear.x = 0.0
            
            if abs(ang) < self.AngularError:
                self.orientationreached = True
                msg.angular.z = 0.0
                self.publisher.publish(msg)
                self.get_logger().info("Orientation Reached")
                return
            else:
                if ang > 0:
                    msg.angular.z = min(1.0,ang)
                else:
                    msg.angular.z = min(-1.0,ang)
                self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    BiliBili = TurtleNigga()
    BiliBili.get_logger().info("Starting BiliBili Turtle autonav")
    BiliBili.get_logger().info("Target X = " + str(BiliBili.targetx))
    BiliBili.get_logger().info("Target Y = " + str(BiliBili.targety))
    BiliBili.get_logger().info("Target Theta = " + str(BiliBili.targetO))
    rclpy.spin(BiliBili)
    rclpy.shutdown()

if __name__ == '__main__':
    main()