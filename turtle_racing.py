import time
import turtle
import random
HEIGHT, WIDTH = 500, 500
COLORS = ['red','green','yellow','black','purple','pink','blue','brown','cyan','orange']

def get_number_of_racers():
    racers=0
    while True:
        racers=input("Enter the number of racers (2-10): ")
        if racers.isdigit():
            racers=int(racers)
        else:
            print("Invalid Input! Please enter a number! ")
            continue
        if 2<=racers<=10:
            return racers
        else:
            print("Number not in range! Please try again! ")

def init_turtle():
    screen=turtle.Screen()
    screen.setup(WIDTH,HEIGHT)
    screen.title("Turtle Racing")

def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors)+1)
    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.penup()
        racer.setpos(-WIDTH//2 + (i+1) * spacingx, -HEIGHT//2 + 20)
        racer.pendown()
        racer.left(90)
        turtles.append(racer)
    return turtles

def race(colors):
    turtles=create_turtles(colors)

    while True:
        for racer in turtles:
            distance=random.randrange(1,20)
            racer.forward(distance)

            x,y = racer.pos()
            if y>= HEIGHT // 2 - 10:
                return colors[turtles.index(racer)]


racers=get_number_of_racers()
init_turtle()
random.shuffle(COLORS)
colors=COLORS[:racers]
winner=race(colors)
print(winner, " turtle won!")