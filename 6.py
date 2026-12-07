import numpy as np
import matplotlib
matplotlib.use('TkAgg')
from scipy.integrate import solve_ivp
from scipy.constants import pi
import matplotlib.pyplot as plt

n = 10000 # Steps
time_span = (0, 40) 
eval_time = np.linspace(time_span[0], time_span[1], n)
g = pi
L = 2
y0 = [1, 0]

def simple_harmonic(t, y):
    x, dx = y
    ddx = -(g/L)*np.sin(x)
    return [dx, ddx]

sol = solve_ivp(simple_harmonic, time_span, y0, t_eval = eval_time)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12,5))
ax1.plot(sol.t, sol.y[0], label="Position")
ax1.plot(sol.t, sol.y[1], label='Velocity')
ax1.legend(loc='lower left')

ax1.set_title('Pos and Vel Graphs')

ax2.plot(sol.y[0], sol.y[1], label='Phase')
ax2.legend()
ax2.set_title('Phase Graph')

plt.tight_layout()
plt.show()