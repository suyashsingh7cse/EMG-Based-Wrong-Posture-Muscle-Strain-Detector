import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random
from itertools import count


# NOTE:
# This script uses randomly generated values to simulate EMG sensor readings
# for dashboard visualization and testing purposes.
# Replace random.randint(200, 800) with real-time EMG sensor data acquisition
# from the ESP32/MyoWare sensors for deployment.

fig, ax = plt.subplots()
x_vals = []
y_vals = []
index = count()

def animate(i):
    x_vals.append(next(index))
    y_vals.append(random.randint(200, 800))  # Replace with real sensor data
    
    ax.clear()
    ax.plot(x_vals, y_vals)
    ax.set_title("Real-time EMG Monitoring")
    ax.set_ylim(0, 1000)

ani = animation.FuncAnimation(fig, animate, interval=1000)
plt.show()