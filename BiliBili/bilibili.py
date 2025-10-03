#Code to make this turtle nigga move to a coord and rotate

import rclpy
import math
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

class TurtleNigga(Node):
    def __init__(self):
        super().__init__('turtle_nigga')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.subscriber = self.create_subscription(Pose, '/turtle1/pose', self.wyanig, 10)
        self.timer = self.create_timer(0.1, self.niggamooove)

        self.currentPose = Pose()
        self.LinearError = 0.001
        self.AngularError = 0.001

        self.targetx = 1.0
        self.targety = 1.0
        self.targetO = math.pi/2

        self.linearKp = 8.0
        self.angularKp = 6.0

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
        ffang = fang - self.currentPose.theta
        ffang = math.atan2(math.sin(ffang), math.cos(ffang))
        
        return ffang

    def niggamooove(self):
        msg = Twist()

        if self.positionreached == False:
            dist = self.targetdist()
            ang = self.targetang()
            orient = self.targetO - self.currentPose.theta
            orient = math.atan2(math.sin(orient), math.cos(orient))

            if dist > self.LinearError:
                if abs(ang) > self.LinearError:
                    msg.linear.x = 0.0
                    msg.angular.z = self.angularKp * ang
                    self.publisher.publish(msg)
                else:
                    msg.linear.x = self.linearKp * dist
                    msg.angular.z = self.angularKp * ang
                    self.publisher.publish(msg)
                    
            elif abs(orient) > self.AngularError:
                msg.linear.x = 0.0
                msg.angular.z = self.angularKp * orient
                self.publisher.publish(msg)
                
            else:
                self.positionreached = True
                msg.linear.x = 0.0
                msg.angular.z = 0.0
                self.publisher.publish(msg)
                self.get_logger().info("Position Reached")
                return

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