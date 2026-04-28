from turtle import Screen, Turtle

print("""               _________             .__                                  
  ____________/   _____/____    _____|  |__ _____    _____ _____    ____  
 /     \_  __ \_____  \\__  \  /  ___/  |  \\__  \  /     \\__  \  /    \ 
|  Y Y  \  | \/        \/ __ \_\___ \|   Y  \/ __ \|  Y Y  \/ __ \|   |  \
|__|_|  /__| /_______  (____  /____  >___|  (____  /__|_|  (____  /___|  /
      \/             \/     \/     \/     \/     \/      \/     \/     \/ """)

def move_forward():
    t.forward(20)

def move_left():
    t.left(20)

def move_right():
    t.right(20)

def move_backward():
    t.backward(20)

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
color_index = 0

def rainbow_mode():
    global color_index
    t.color(colors[color_index])
    color_index = (color_index + 1) % len(colors) 
    s.ontimer(rainbow_mode, 500)

def clear_screen():
    t.clear()
    t.penup()
    t.home()
    t.pendown()

s = Screen()
t = Turtle()
t.speed(0)
t.pensize(5)

s.listen()
s.onkey(move_left, "a")
s.onkey(move_forward, "w")
s.onkey(move_right, "d")
s.onkey(move_backward, "s")
s.onkey(clear_screen, "c")
s.onkey(rainbow_mode, "i") 

s.exitonclick()
