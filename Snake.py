import random, os, time, unittest, curses

stdscr = curses.initscr()
curses.noecho()
curses.cbreak()


direction = 0
# 0: north, 1: east, 2: south, 3: east

mapx, mapy = 20, 20
size = 4
x_pos, y_pos = 10, 10

def clear():
    os.system("clear")

pos_buffer = [(x_pos, y_pos)]
def snake_buffer():
    if pos_buffer < size:
        pos_buffer.append((x_pos,y_pos))
    else:
        pos_buffer.append((x_pos,y_pos))
        pos_buffer.delete[0]

def turning():
