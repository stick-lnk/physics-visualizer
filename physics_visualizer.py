import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Input parameters
# Object A lands later than object B, so A must be thrown vertically upward
g = float(input("Enter gravitational acceleration g (m/s^2): "))
h = float(input("Enter initial height h (m): "))
delta_t = float(input("Enter landing time difference (s): "))

# Declare the symbolic variables
t_A, t_B, v_0 = sp.symbols('t_A, t_B, v_0', nonnegative=True, real=True)

# Solve for t_B (free fall)
eq_B = sp.Eq(h, 0.5*g*t_B**2)
sol_t_B = sp.solve(eq_B, t_B)[0]

# Solve for t_A (A lands delta_t seconds after B)
eq_delay = sp.Eq(t_A - sol_t_B, delta_t)
sol_t_A = sp.solve(eq_delay, t_A)[0]

# Solve for v_0
eq_A = sp.Eq(h + v_0*sol_t_A, 0.5*g*sol_t_A**2)
sol_v_0 = sp.solve(eq_A, v_0)[0]

# Convert the symbolic results to floats for plotting
v0_val, tB_val, tA_val = float(sol_v_0), float(sol_t_B), float(sol_t_A)
print(f'Flight time of object B: {tB_val} s')
print(f'Flight time of object A: {tA_val} s')
print(f'Initial velocity of object A: {v0_val} m/s')

# Plot height versus time
plt.figure(figsize=(8, 5))
# 1000 evenly spaced time samples from launch to landing for each object
t_arr_A = np.linspace(0, tA_val, 1000)
t_arr_B = np.linspace(0, tB_val, 1000)
# Heights of B and A at each time sample
h_B = h - 0.5*g*t_arr_B**2
h_A = h + v0_val*t_arr_A - 0.5*g*t_arr_A**2
plt.plot(t_arr_A, h_A, color="red", label="Object A")
plt.plot(t_arr_B, h_B, color="blue", label="Object B")
plt.title("Height versus Time")
plt.xlabel("Time (s)")
plt.ylabel("Height (m)")
plt.grid(True)
plt.legend()
plt.show()

# Animation
# Time samples, one per frame
t_ani = np.linspace(0, tA_val, 120)
# Heights of A and B at each frame
y_A = h + v0_val*t_ani - 0.5*g*t_ani**2
y_B = np.zeros(len(t_ani))
# B lands before the animation ends, so it only moves until tB_val
# and then stays on the ground
for i, t in enumerate(t_ani):
    if t <= tB_val:
        y_B[i] = h - 0.5*g*t**2
    else:
        y_B[i] = 0
# Keep A at x = 0 and B at x = 1 so they are easy to tell apart
x_A = np.zeros(len(t_ani))
x_B = np.ones(len(t_ani))
fig, ax = plt.subplots()
scat_A = ax.scatter(x_A[0], y_A[0], color="red", marker="o", label="Object A")
scat_B = ax.scatter(x_B[0], y_B[0], color="blue", marker="o", label="Object B")
y_max = np.max(y_A)*1.1  # leave some headroom above the highest point
ax.set_xticks([0, 1], labels=(['Object A', 'Object B']))
ax.set_ylabel('Height y (m)')
ax.set_title('Motion of the Two Objects')
ax.grid(True)
ax.set(xlim=(-1, 3), ylim=(0, y_max))
ax.legend(loc='upper right')
time = ax.text(2, 1, '', fontsize=12)  # elapsed time display


# Update the positions of A and B for each animation frame
def update(frame):
    pos_A = np.array([[x_A[frame], y_A[frame]]])
    pos_B = np.array([[x_B[frame], y_B[frame]]])
    scat_A.set_offsets(pos_A)
    scat_B.set_offsets(pos_B)

    # Update the elapsed time display
    current_time = t_ani[frame]
    time.set_text(f'time: {current_time:.2f} s')

    return scat_A, scat_B, time


ani = animation.FuncAnimation(fig=fig, func=update, frames=len(t_ani), interval=30,)
plt.show()
