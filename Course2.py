# --== Import ==--
from picarx import Picarx
import time

# --== Define ==--
px = Picarx()

speed = 100
straightAngle = 3 # Compensating for servo's inaccuracy
distanceThreshold = 30
turnAngle = 45
turnTime = 0.5

# --== Function ==--
def turnRight(): # Three point turn to the right
    print("Turning right.")
    
    # First right turn
    px.forward(-speed)
    px.set_dir_servo_angle(turnAngle)
    time.sleep(turnTime)
    
    px.stop()
    
    # Reverse left turn
    px.forward(speed)
    px.set_dir_servo_angle(-turnAngle)
    time.sleep(turnTime)
    
    px.stop()
    
    # Final right turn
    px.forward(-speed)
    px.set_dir_servo_angle(turnAngle)
    time.sleep(turnTime)
    
    px.set_dir_servo_angle(straightAngle)

# --== Main ==--
try:
    # Set straight and move forward
    px.set_dir_servo_angle(straightAngle)
    px.forward(-speed)
    
    # Main Loop
    while True:
        # Detect the distance and print it
        distance = round(px.ultrasonic.read(), 1)
        print("Distance: ", distance)
        
        # If the distance is less than or equal to the threshold, turn right
        if distance <= distanceThreshold:
            turnRight()
            
# Stop the car when the program is stopped
finally:
    px.stop()
    time.sleep(0.5)