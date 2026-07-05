#this is the kernel module for 2d shapes in the app. it shall accept contracts from the orchestrator to execute calculations
#it will call parsers.py to help with data handling
import math

pi = math.pi

def circle(radius):
     area = ((pi)*(radius**2))
     circumference  = ((pi)*(2*radius))

     return {
          'area': area,
          'circumference' : circumference
     }

def triangle(base, height):
     area = (((0.5)*base)*height)
     #next version if any, will be able to calculate triangle perimeter
     return {'area': area}

def square(side):
     area = (side**2)
     perimeter = (side*4)

     return {
          'area': area,
          'perimeter': perimeter
     }

def semiCircle(radius):
     area = ((pi)*(0.5)*(radius**2))
     perimeter = ((pi)*(2*radius)*(0.5))

     return {
          'area': area,
          'perimeter' : perimeter
     }

def rectangle(length, width):
     area = length * width
     perimeter = (2*(length+ width))

     return {
          'area' : area,
          'perimeter' : perimeter
     }