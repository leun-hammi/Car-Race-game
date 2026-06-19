import turtle

road = turtle.Screen()
blue = turtle.Turtle()
red = turtle.Turtle()
finish_line_blue = turtle.Turtle()
finish_line_red = turtle.Turtle()

road.bgpic("Race.gif")

#finishing blue
finish_line_blue.setheading(270)
finish_line_blue.penup()
finish_line_blue.goto(-100,250)
#finishing red
finish_line_red.setheading(270)
finish_line_red.penup()
finish_line_red.goto(100,250)

#blue
blue.setheading(90)
blue.penup()
blue.goto(-100,-180)
road.addshape("Blue-Car.gif")
blue.shape("Blue-Car.gif")
#moving blue
def bluecar():
    blue.forward(10)

turtle.onkeypress(bluecar,"Up")

#red
red.setheading(90)
red.penup()
red.goto(100,-180)
road.addshape("Red-Car.gif")
red.shape("Red-Car.gif")
#Moving red
def redcar():
    red.forward(10)
    
turtle.onkeypress(redcar,"w")

turtle.listen()


#winning
while True:
    road.update()
    if red.distance(finish_line_red)<10:
        road.bgpic("Red-Car-Wins.gif")
    if blue.distance(finish_line_blue)<10:
        road.bgpic("Blue-Car-Wins.gif")    

turtle.done()
