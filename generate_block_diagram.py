# Create a simple block diagram image
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np

fig, ax = plt.subplots(1, 1, figsize=(10, 6))
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
ax.axis('off')

# Central Raspberry Pi
rpi = FancyBboxPatch((4, 2.5), 2, 1.2, boxstyle="round,pad=0.1", 
                     edgecolor='darkblue', facecolor='lightblue', linewidth=2.5)
ax.add_patch(rpi)
ax.text(5, 3.1, 'Raspberry Pi', ha='center', va='center', fontsize=12, fontweight='bold')

# Input - Camera
camera = FancyBboxPatch((0.5, 2.7), 1.5, 0.8, boxstyle="round,pad=0.05", 
                        edgecolor='green', facecolor='lightgreen', linewidth=2)
ax.add_patch(camera)
ax.text(1.25, 3.1, 'USB Camera', ha='center', va='center', fontsize=10, fontweight='bold')

# Power
power = FancyBboxPatch((4.25, 4.5), 1.5, 0.6, boxstyle="round,pad=0.05", 
                       edgecolor='orange', facecolor='#FFE5CC', linewidth=2)
ax.add_patch(power)
ax.text(5, 4.8, 'Power Supply', ha='center', va='center', fontsize=10, fontweight='bold')

# Outputs
gsm = FancyBboxPatch((7.5, 4), 1.8, 0.7, boxstyle="round,pad=0.05", 
                     edgecolor='red', facecolor='#FFCCCC', linewidth=2)
ax.add_patch(gsm)
ax.text(8.4, 4.35, 'GSM Module', ha='center', va='center', fontsize=10, fontweight='bold')

buzzer = FancyBboxPatch((7.5, 2.9), 1.8, 0.7, boxstyle="round,pad=0.05", 
                        edgecolor='purple', facecolor='#E6CCFF', linewidth=2)
ax.add_patch(buzzer)
ax.text(8.4, 3.25, 'Buzzer', ha='center', va='center', fontsize=10, fontweight='bold')

lcd = FancyBboxPatch((7.5, 1.8), 1.8, 0.7, boxstyle="round,pad=0.05", 
                     edgecolor='cyan', facecolor='lightcyan', linewidth=2)
ax.add_patch(lcd)
ax.text(8.4, 2.15, 'LCD Display', ha='center', va='center', fontsize=10, fontweight='bold')

cloud = FancyBboxPatch((7.5, 0.5), 1.8, 0.8, boxstyle="round,pad=0.05", 
                       edgecolor='gray', facecolor='lightgray', linewidth=2)
ax.add_patch(cloud)
ax.text(8.4, 0.9, 'ThingSpeak', ha='center', va='center', fontsize=10, fontweight='bold')

# Arrows
arrow1 = FancyArrowPatch((2, 3.1), (4, 3.1), arrowstyle='->', mutation_scale=20, 
                         linewidth=2.5, color='green')
ax.add_patch(arrow1)

arrow2 = FancyArrowPatch((5, 4.5), (5, 3.7), arrowstyle='->', mutation_scale=20, 
                         linewidth=2.5, color='orange')
ax.add_patch(arrow2)

arrow3 = FancyArrowPatch((6, 3.5), (7.5, 4.3), arrowstyle='->', mutation_scale=20, 
                         linewidth=2, color='red')
ax.add_patch(arrow3)

arrow4 = FancyArrowPatch((6, 3.1), (7.5, 3.25), arrowstyle='->', mutation_scale=20, 
                         linewidth=2, color='purple')
ax.add_patch(arrow4)

arrow5 = FancyArrowPatch((6, 2.7), (7.5, 2.15), arrowstyle='->', mutation_scale=20, 
                         linewidth=2, color='cyan')
ax.add_patch(arrow5)

arrow6 = FancyArrowPatch((6, 2.5), (7.5, 0.9), arrowstyle='->', mutation_scale=20, 
                         linewidth=2, color='gray', linestyle='dashed')
ax.add_patch(arrow6)

plt.tight_layout()
plt.savefig('block_diagram.png', dpi=300, bbox_inches='tight', facecolor='white')
print("Block diagram saved as 'block_diagram.png'")
plt.close()
