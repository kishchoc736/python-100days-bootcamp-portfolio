# from turtle import Turtle, Screen
#
# timmy = Turtle()
# print(timmy)
# timmy.shape("turtle")
# timmy.color("red", "green")
# timmy.forward(100)
#
# my_screen = Screen()
# print(my_screen.canvheight)
# my_screen.exitonclick()

from prettytable import PrettyTable

table = PrettyTable()

# Lets add data to this row by row
# Data concerning different cities in Australia

table.field_names = ["City name", "Area", "Population", "Annual Rainfall"]

# The 1st row
table.add_row(["Melbourne", 1566, 3806092, 646.9])

# Left align the table
table.align = "l"

print(table)