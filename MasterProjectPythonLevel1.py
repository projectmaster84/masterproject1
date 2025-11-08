import turtle
a=turtle.Turtle()

a.shape("turtle")
screen=turtle.Screen()
def left():
  a.left(10)
def right():
  a.right(10)
screen.onkey(right,"Right")
screen.onkey(left,"Left")
screen.listen()

def red():
  a.color("red")

  
def orange():
  a.color("orange") 
  
  
def yellow():
  a.color("yellow")

  
def green():
  a.color("green") 


def blue():
  a.color("blue")

  
def purple():
  a.color("purple") 
  

def Darkgoldenrod():
  a.color("Darkgoldenrod") 


 
def coral():
  a.color("coral")   



def aquamarine():
  a.color("aquamarine")
  
  
def magenta():
  a.color("magenta")
  
  
  
def SpringGreen():
  a.color("SpringGreen")
 
 
 
 
def wheat():
  a.color("wheat") 
  
  
  
  
def navy():
  a.color("navy") 
  
  
  
def firebrick():
  a.color("firebrick") 
  
  
  
def hotpink():
  a.color("hotpink")
  
  
screen.onkey(red,"R")  
screen.onkey(orange,"O")  
screen.onkey(yellow,"Y")  
screen.onkey(green,"G")  
screen.onkey(blue,"B")  
screen.onkey(purple,"P")  
screen.onkey(Darkgoldenrod,"D")
screen.onkey(coral,"C")
screen.onkey(aquamarine,"A")
screen.onkey(magenta,"M")
screen.onkey(SpringGreen,"S")
screen.onkey(wheat,"W")
screen.onkey(navy,"N")
screen.onkey(firebrick,"F")
screen.onkey(hotpink,"H")
screen.listen()
  
  
  
  
  
while True:
  a.forward(1)