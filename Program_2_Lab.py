"""
usage of formula:
v=2at(since ball goes up and then comes down)
h=at^2+2bt
"""
#Program 2
a=-16
b=float(input("Enter the velocity"))
pHeight=float(input("Enter the player height"))
t=float(-b/(2*a))
print("Time: ",t, " seconds")
h=(a*(t**2))+(b*t)
print("Height is: ", h , " feet")
h+=pHeight
print("Total Height: ", h ," feet")


