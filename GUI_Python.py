import turtle
    
def sketch(fiblist):
    # Set up the screen
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Fibonacci Spiral representing Golden Ratio")
    
    # Create a turtle object
    t = turtle.Turtle()
    t.speed(10)  # Set the drawing speed to fast

    # Initial position of turtle
    x, y = 0, 0
    angle = 90  # Start with an upward direction

    # Draw only the arcs (curves)
    for i in range(2, len(fiblist)):
        # Create a quarter-circle arc
        t.penup()
        t.goto(x, y)  # Go to the starting position for each arc
        t.pendown()
        t.setheading(angle)  # Set the heading to the current angle
        t.circle(fiblist[i] * 0.5, 90)  # Scale the radius by 0.5

        # Update the position for the next arc
        # The position will be the end of the current arc
        x, y = t.xcor(), t.ycor()
        angle += 90  # Rotate by 90 degrees for the next arc

    # Hide the turtle and finish
    t.hideturtle()
    turtle.done()