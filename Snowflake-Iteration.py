import turtle


lsystem_iterations = int(input("The iteration number of the pattern:"))

lsystem_string = "0FM--FM--FM--FM--FM--FM"
lsystem_rules = [ "F=1AA++++>0AA--1F1AN^++1AF0--AA1<++++AA0" , "M=[++>A+A--1A^++A0--A<]" , "N=[0+>A+A--1A^++A0--A<]"]
lsystem_length = 10
lsystem_angle = 30
lsystem_start_pos = (-100, 0)
lsystem_start_angle = 45
lsystem_colors = ["deepskyblue" , "cyan"]
lsystem_width = 5


pos = []
x = False

for i in range(lsystem_iterations) :
    result = ""
    for j in lsystem_string :
        for k in range(len(lsystem_rules)) :
            if j == lsystem_rules[k][0]:
                result = result + lsystem_rules[k][2:]
                x = True
                break
        if x != True :
            result = result + j
        x = False
    lsystem_string = result
    
print(lsystem_string)

turtle.up()
turtle.seth(lsystem_start_angle)
turtle.goto(lsystem_start_pos)
turtle.speed(10)
turtle.width(lsystem_width)
turtle.down()

for i in lsystem_string :
    if i in "ABCDEF":
        turtle.forward(lsystem_length)
    elif i in "GHIJKL" :
        turtle.up()
        turtle.forward(lsystem_length)
        turtle.down()
    elif i in "MNOPQRSTUVWXYZ" :
        continue
    elif i == "[" :
        pos.append([turtle.pos(),turtle.heading()])
    elif i == "]" :
        turtle.up()
        turtle.goto(pos[-1][0])
        turtle.seth(pos[-1][1])
        turtle.down()
        pos.pop()
    elif i == "^" :
        turtle.left(180)
    elif i == "+" :
        turtle.left(lsystem_angle)
    elif i == "-" :
        turtle.right(lsystem_angle)
    elif i == "<" :
        turtle.width(turtle.width() + 1)
    elif i == ">" :
        turtle.width(turtle.width() - 1)
    else :
        turtle.color(lsystem_colors[int(i)])
