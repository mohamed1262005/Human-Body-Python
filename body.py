import turtle ,pandas

window =turtle.Screen()
window.bgcolor("black")
window.bgpic("body2.gif")
window.setup(930,770)


data =pandas.read_csv("body_organ.csv")

body =data.organ.to_list()

organs = []
organs_forget = []

while len(organs) <11 :
    answer =window.textinput(title=f"{len(organs)}/11 guessed",prompt="Write the organs ").lower()
    if answer in body:
        organs.append(answer)
        t =turtle.Turtle()
        t.penup()
        t.hideturtle()
        t.color("orange")
        organ_x =data[data.organ == answer]["x"].item()
        organ_y =data[data.organ == answer]["y"].item()
        t.goto(x =organ_x,y=organ_y)
        # t.fillcolor("white")
        # t.begin_fill()
        # t.circle(25)
        # t.end_fill()
        t.write(answer,font=("arial",20,"normal"))

    elif answer == "exit":
        for i in body :
            if i not in organs :
                organs_forget.append(i)
        if len(organs) <11 :
            pandas.DataFrame(organs_forget).to_csv("Organs.csv")
        
        break
