import turtle
turtle.setworldcoordinates(-1.5, -2,1.5, 2)
turtle.shape('turtle')
passos = [(0.25,0), (0.3, - 0.23), (0.3, -0.23), (0.5, -0.23), (0.4, 0.23), (0.2, 0), (0.09, -0.23), (0.35, -0.23), (0.44, 0), (0.05, 0)]
turtle.color('blue')
turtle.begin_fill()
turtle.pensize(3)
turtle.shapesize(0.5, 0.5, 0.5)
turtle.right(180)
for passo in range(len(passos)):
    turtle.fd(passos[passo][0])
    turtle.circle(passos[passo][1],90)
    if passo == 0:
        turtle.right(180)
    elif passo == 5:
        turtle.right(180)
    elif passo == 9:
        turtle.end_fill()
        turtle.up()
        turtle.color('white')
        turtle.shape('circle')
        turtle.teleport(-0.12, 0.2)
        turtle.stamp()
turtle.up()
turtle.teleport(0.2, -0.9)
turtle.down()
turtle.left(180)
turtle.shape('turtle')
turtle.color('gold')
turtle.begin_fill()
for passo in range(len(passos)):
    turtle.fd(passos[passo][0])
    turtle.circle(passos[passo][1], 90)
    if passo == 0:
        turtle.right(180)
    elif passo == 5:
        turtle.right(180)
    elif passo == 9:
        turtle.end_fill()
        turtle.up()
        turtle.color('white')
        turtle.teleport(0.27, -1.1)
        turtle.shape('circle')
        turtle.stamp()
turtle.end_fill()
turtle.mainloop()
