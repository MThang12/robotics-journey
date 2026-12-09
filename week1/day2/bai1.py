import math 
def rpm_to_mps(rpm, wheel_diameter):
    circumference = 2 * math.pi * wheel_diameter
    return rpm * circumference / 60
print(f"Bài 1: {rpm_to_mps(100, 0.033):.4f} m/s") 


