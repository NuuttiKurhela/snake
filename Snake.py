import random, os, time , curses

game = 1
size = 4
mapx, mapy = 20, 20
x_pos, y_pos = 10, 10
pos_buffer = [(x_pos, y_pos)]
directions = ["north" , "south" , "east" , "west"]
direction = directions[0]


def clear():
    os.system("clear")

def snake_buffer():
    pos_buffer.append((x_pos,y_pos))
    if size < len(pos_buffer):
        pos_buffer.delete[0]

def update():
    if direction  == "north":
        ypos += 1
    elif direction == "south":
        ypos -= 1
    elif direction == "east":
        xpos += 1
    elif direction == "west":
        xpos -= 1
        


def render():
    clear()
    for y in range(mapy):
        for x in range(mapx):
            if (x == 0 or mapx) or (y == 0 or mapy):
                print("#", end="")
                #walls
            elif x , y == xpos , ypos:
                print("X" , end="")
                #head
            elif (x , y) in pos_buffer:
                print("x" , end="")
                #body

            else:
                print(" " , end="")






while game == 1:
    time.sleep(0.5)
    update()
    pos_buffer()
    render()
