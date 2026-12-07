import matplotlib
import numpy as np
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.exp(-x/3)*np.sin(x*3)
plt.plot(x,y,'m-')
plt.plot(x, 0.3*np.sin(x*3), 'g-')
plt.legend(['damped', 'constant amplitude'], loc='upper right')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.show()
