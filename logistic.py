import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(-10, 10, 400)
fig, axes = plt.subplots(2, 2, figsize=(10, 8), sharey=True)
ax1, ax2, ax3, ax4 = axes.flatten()
#=====标准逻辑函数=====
L = 1
k = 1
x0 = 0
y = L / (1 + np.exp(-k * (x - x0)))
ax1.plot(x, y,label = 'Standard Logistic Function')
ax1.set_xlabel('x')
ax1.set_ylabel('f(x)')
ax1.legend()
ax4.grid(True)
#=====子图=====
L2 = 2
k = 1
x0 = 0
y = L2 / (1 + np.exp(-k * (x - x0)))
ax2.plot(x, y,label = 'Subplot 1')
ax2.set_xlabel('x')
ax2.set_ylabel('f(x)')
ax2.legend()
ax4.grid(True)
#====子图=====
L3 = 1
k3 = 2
x0 = 0
y = L3 / (1 + np.exp(-k3 * (x - x0)))
ax3.plot(x, y,label = 'Subplot 2')
ax3.set_xlabel('x')
ax3.set_ylabel('f(x)')
ax3.legend()
ax4.grid(True)
#====子图=====
L4 = 1
k4 = 1
x04 = 3
y4 = L4 / (1 + np.exp(-k4 * (x - x04)))
ax4.plot(x, y4, label='Subplot 3', color='red')
ax4.set_xlabel('x')
ax4.set_ylabel('f(x)')
ax4.legend()
ax4.grid(True)


plt.tight_layout() # 防重叠
plt.show()