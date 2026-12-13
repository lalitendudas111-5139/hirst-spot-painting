colour_list=[(226, 225, 222), (206, 78, 6), (226, 219, 222), (8, 12, 48), (105, 192, 177), (228, 39, 65)]

import turtle
import random

turtle.colormode(255)

tim=turtle.Turtle()

def move():
    tim.dot(20,random.choice(colour_list))
    tim.penup()
    tim.forward(50)
    tim.pendown()

def left():
    tim.left(90)
    tim.penup()
    tim.forward(50)
    tim.pendown()
    tim.left(90)
    
def right():
    tim.right(90)
    tim.penup()
    tim.forward(50)
    tim.pendown()
    tim.right(90)  

tim.penup()
tim.setheading(225)
tim.forward(300) 
tim.pendown()
tim.setheading(0) 

for go in range(5):  
     
    for _ in range(10):
        move()

    tim.dot(20,random.choice(colour_list))   
    
    left()

    for _ in range(10):
        move()
        
    tim.dot(20,random.choice(colour_list))

    right()

tim.speed("fastest")
screen=turtle.Screen()
screen.exitonclick()