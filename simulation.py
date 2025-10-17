import matplotlib.pyplot as plt
import matplotlib.animation as animation
from dataclasses import dataclass    #container for data
import numpy as np

@dataclass       
class State:
    xpos : float
    ypos : float
    xvel : float
    xacc : float
    
deltaT = 1
time_elapsed = 0
#Cross Sectional Area * drag coeff 
a = 1.1

air_density = 1.225

#let the mass of the car be 798kgs
m=798

def step (state:State) -> State:
    new_xpos = state.xpos + state.xvel * deltaT
    new_ypos = state.ypos
    new_xacc = state.xacc
    drag = 0.5 * a * air_density * (state.xvel**2)
    drag_acc = -np.sign(state.xvel) * (drag / m)
    total_acc = state.xacc + drag_acc
    new_xvel = state.xvel + total_acc
    drag = 0.5 * a * air_density * (new_xvel**2)
    sNew = State(
        xpos = new_xpos,
        ypos = new_ypos,
        xvel = new_xvel,
        xacc = new_xacc
    )
    if new_xvel < 0:
        new_xacc = 0
        new_xvel = 0
    return sNew    
def animate (i):
    global s0, time_elapsed
    time_elapsed += deltaT
    s0 = step(s0)
    ax.clear()
    ax.scatter([s0.xpos], [s0.ypos], s = 300, color = 'red')
    ax.set_xlim(0,200)
    if time_elapsed < 10.0:
        s0.xacc = 2
    else:
        s0.xacc = -4
    if s0.xvel < 0:
        s0.xacc = 0
        s0.xvel = 0
    ax.set_ylim(0,10)
    return ax

s0 = State(
    xpos = 0,
    ypos = 2,
    xvel = 0,
    xacc = 2
)

fig = plt.figure(figsize=(3,3), dpi=150)
ax = fig.add_subplot(111)
ax.grid()
ax.set_xlim(0,30)
ax.set_ylim(0, 10)
plt.pause(5)
ani = animation.FuncAnimation(fig, animate, interval=100)
plt.show()
