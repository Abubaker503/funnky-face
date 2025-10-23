from turtle import *

class Face:
    def __init__(self, xpos, ypos):
        self.size = 90
        self.coord = (xpos, ypos)
        self.noseSize = 'small'

    def setSize(self, radius):
        self.size = radius

    def goHome(self):
        penup()
        goto(self.coord)
        setheading(0)

    def drawOutline(self):
        self.goHome()
        penup()
        forward(self.size)
        left(90)
        pendown()
        circle(self.size)
        self.goHome()

    def drawEye(self, turn):
        self.goHome()
        penup()
        left(turn)
        forward(self.size / 2)
        pendown()
        dot(self.size / 10)
        self.goHome()

    def drawMouth(self):
        self.goHome()
        penup()
        right(135)
        forward(self.size / 1.7)
        left(90)
        pendown()
        circle(self.size / 1.7, 90)
        self.goHome()

    def drawNose(self):
        self.goHome()
        if self.noseSize == 'large':
            dot(self.size / 2, "grey")
        elif self.noseSize == 'small':
            dot(self.size / 6, "grey")
        else:
            dot(self.size / 4, "grey")

    def drawFace(self):
        self.goHome()
        pensize(3)
        speed(0)
        self.drawOutline()
        self.drawEye(135)
        self.drawEye(45)
        self.drawMouth()
        self.drawNose()
        pensize(5)

# Create the face object
f1 = Face(0, 0)
f1.drawFace()

showturtle()
done()
