import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, Slider
from scipy.integrate import solve_ivp

v0 = 10
theta = 20
x = np.linspace(0, 10, 100)
g = 9.81

roh = 1.225
Cd = 0.47
A = 0.01
v_x = v0 * np.cos(np.radians(theta))
v_y = v0 * np.sin(np.radians(theta))
b = 0.5 * roh * Cd * A
m = 0.1

def y(x, g, v0, theta):
    return x * np.tan(np.radians(theta)) - (g * x**2) / (2 * v0**2 * np.cos(np.radians(theta))**2)

def no_drag(t, state):
    x, y, v_x, v_y = state
    return [v_x, v_y, 0, -g]

def distance(v0_val, theta_val):
    # Reichweite ohne Luftwiderstand
    return (v0_val**2 * np.sin(2 * np.radians(theta_val))) / g

def drag(t, state):
    x, y, v_x, v_y = state
    v = np.sqrt(v_x**2 + v_y**2)
    if v > 0:
        a_x = -(b/m) * v * v_x
        a_y = -g - (b/m) * v * v_y
    else:
        a_x = 0
        a_y = -g
    return [v_x, v_y, a_x, a_y]

def hit_ground(t, state):
    return state[1]

hit_ground.terminal = True  # type: ignore
hit_ground.direction = -1  # type: ignore


state0 = [0, 0, v0 * np.cos(np.radians(theta)), v0 * np.sin(np.radians(theta))]

sol_no_drag = solve_ivp(no_drag, [0, 10], state0, t_eval=np.linspace(0, 10, 1000), events=hit_ground)
sol_drag = solve_ivp(drag, [0, 10], state0, t_eval=np.linspace(0, 10, 1000), events=hit_ground)

x_drag = sol_drag.y[0]
y_drag = sol_drag.y[1]
x_no_drag = np.linspace(0, distance(v0, theta), 100)
y_no_drag = y(x_no_drag, g, v0, theta)

fig = plt.figure(facecolor='black', figsize=(12, 6))
ax_plot = fig.add_axes((0.05, 0.35, 0.9, 0.6))

# Slider axes
ax_v0 = fig.add_axes((0.25, 0.25, 0.55, 0.03))
ax_theta = fig.add_axes((0.25, 0.18, 0.55, 0.03))
ax_m = fig.add_axes((0.25, 0.11, 0.55, 0.03))

slider_v0 = Slider(ax_v0, 'v0 (m/s)', 5, 30, valinit=10, color='cyan')
slider_theta = Slider(ax_theta, 'theta (Grad)', 10, 89, valinit=45, color='cyan')
slider_m = Slider(ax_m, 'Masse (kg)', 0.01, 5, valinit=0.1, color='cyan')

# Styling
slider_v0.label.set_color('white')
slider_theta.label.set_color('white')
slider_m.label.set_color('white')
slider_v0.valtext.set_color('white')
slider_theta.valtext.set_color('white')
slider_m.valtext.set_color('white')


ax_btn = fig.add_axes((0.4, 0.02, 0.2, 0.06))
btn = Button(ax_btn, 'New Throw', color='gray', hovercolor='white')
ax_btn.set_zorder(10)
btn.ax.set_zorder(10)


def update(frame):
    ax_plot.cla()
    min_no_drag_frame = min(frame, len(x_no_drag)-1)
    min_drag_frame = min(frame, len(x_drag)-1)
    trajectory_no_drag = ax_plot.plot(x_no_drag[:min_no_drag_frame], y_no_drag[:min_no_drag_frame], color='white')
    reddot_no_drag = ax_plot.scatter(x_no_drag[min_no_drag_frame], y_no_drag[min_no_drag_frame], color='red')
    trajectory_drag = ax_plot.plot(x_drag[:min_drag_frame], y_drag[:min_drag_frame], color='yellow')
    reddot_drag = ax_plot.scatter(x_drag[min_drag_frame], y_drag[min_drag_frame], color='red')
    ax_plot.set_title("Projectile Motion", color='white')
    # x_max = max(x_no_drag[-1], x_drag[-1])
    # y_max = max(max(y_no_drag), max(y_drag))
    # ax_plot.set_xlim(0, x_max * 1.2)
    # ax_plot.set_ylim(0, y_max * 1.2)
    ax_plot.set_facecolor('black')
    ax_plot.axis('off')
    return [trajectory_no_drag, reddot_no_drag, trajectory_drag, reddot_drag]

projectile = None

def no_drag_new(t, state):
    x, y, v_x, v_y = state
    return [v_x, v_y, 0, -g]

def drag_new(t, state):
    m = slider_m.val
    b = 0.5 * roh * Cd * A
    x, y, v_x, v_y = state
    v = np.sqrt(v_x**2 + v_y**2)
    if v > 0:
        a_x = -(b/m) * v * v_x
        a_y = -g - (b/m) * v * v_y
    else:
        a_x = 0
        a_y = -g
    return [v_x, v_y, a_x, a_y]

def new_throw(event):
    global projectile, x_drag, y_drag, x_no_drag, y_no_drag, n_frames

    print('new_throw called, event:', type(event))
    v0 = slider_v0.val
    theta = slider_theta.val

    state0 = [0, 0, v0 * np.cos(np.radians(theta)), v0 * np.sin(np.radians(theta))]

    sol_no_drag = solve_ivp(no_drag_new, [0, 20], state0, t_eval=np.linspace(0, 20, 1000), events=hit_ground)
    sol_drag = solve_ivp(drag_new, [0, 20], state0, t_eval=np.linspace(0, 20, 1000), events=hit_ground)

    x_drag = sol_drag.y[0]
    y_drag = sol_drag.y[1]
    x_no_drag = sol_no_drag.y[0]
    y_no_drag = sol_no_drag.y[1]

    n_frames = max(len(x_no_drag), len(x_drag))

    projectile = FuncAnimation(fig, update, interval=dt, frames=n_frames, repeat=False)
    fig.canvas.draw()

btn.on_clicked(new_throw)


dt = 20 # distance(theta) / len(x)
n_frames = max(len(x_no_drag), len(x_drag))

projectile = FuncAnimation(fig, update, interval=dt, frames=n_frames, repeat=False)

plt.show()