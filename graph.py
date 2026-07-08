import matplotlib.pyplot as plt
import numpy as np
n = np.linspace(1, 50, 500)

y_log   = np.log2(n)          
y_n     = n                   
y_nlogn = n * np.log2(n)     
y_n2    = n**2               


plt.figure(figsize=(10, 6))

plt.plot(n, y_log,   label='log n',     linewidth=2.5, color='blue')
plt.plot(n, y_n,     label='n',         linewidth=2.5, color='green')
plt.plot(n, y_nlogn, label='n log n',   linewidth=2.5, color='orange')
plt.plot(n, y_n2,    label='n²',        linewidth=2.5, color='red')

plt.xlabel('Number of elements (n)', fontsize=13)
plt.ylabel('Time (operations)', fontsize=13)
plt.title('Comparison of Running Times', fontsize=15, fontweight='bold')
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=12)

plt.ylim(0, 100)  

plt.savefig('running_times.png', dpi=300, bbox_inches='tight')

plt.show()

print("Graph saved as 'running_times.png' in the current folder.")