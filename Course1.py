from picarx import Picarx
import time

try:
    px = Picarx()
    
    #for x in range(0, 35):
    #   px.set_dir_servo_angle(x)
    #   time.sleep(0.05)
    #for x in range(35, -35):
    #   px.set_dir_servo_angle(x)
    #   time.sleep(0.05)
    #for x in range(-35, 0):
    #   px.set_dir_servo_angle(x)
    #   time.sleep(0.05)
    
    px.set_dir_servo_angle(0) # Reset angle to 0
    px.forward(-100) # Movement
    time.sleep(1.4) # Waiting
    
    px.set_dir_servo_angle(-35) # Turning (negative is left, positive is right)
    time.sleep(1.4)
    
    px.set_dir_servo_angle(0)
    time.sleep(1.4)
    
    px.set_dir_servo_angle(35)
    time.sleep(1.3)
    
    #px.set_dir_servo_angle(0)
    #time.sleep(0.5)
    
    #px.set_dir_servo_angle(35)
    #time.sleep(1.2)
    
    px.set_dir_servo_angle(2)
    time.sleep(4.1)
    
    px.set_dir_servo_angle(45)
    time.sleep(1.75)
    
    px.set_dir_servo_angle(1)
    time.sleep(2.5)
    
    px.set_dir_servo_angle(30)
    time.sleep(1)
    
    px.set_dir_servo_angle(0)
    time.sleep(0.75)
    
    px.set_dir_servo_angle(-30)
    time.sleep(1.4)
    
    px.set_dir_servo_angle(20)
    time.sleep(1.2)
    
    px.set_dir_servo_angle(1)
    time.sleep(0.75)
    
    px.stop() # Stops car
finally:
    px.stop()
    time.sleep(0.2)