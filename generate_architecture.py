import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# Create figure
fig, ax = plt.subplots(1, 1, figsize=(12, 10))
ax.set_xlim(0, 10)
ax.set_ylim(0, 12)
ax.axis('off')

# Title
ax.text(5, 11.5, 'Smart Crowd Monitoring System Architecture', 
        ha='center', fontsize=16, fontweight='bold')

# Input Layer
input_box = FancyBboxPatch((3.5, 9.5), 3, 0.8, boxstyle="round,pad=0.1", 
                           edgecolor='green', facecolor='lightgreen', linewidth=2)
ax.add_patch(input_box)
ax.text(5, 9.9, 'USB Web Camera', ha='center', va='center', fontsize=11, fontweight='bold')

# Processing Layer - Main Box
proc_box = FancyBboxPatch((1, 5.5), 8, 3, boxstyle="round,pad=0.1", 
                          edgecolor='blue', facecolor='lightblue', linewidth=2, alpha=0.3)
ax.add_patch(proc_box)
ax.text(5, 8.7, 'Processing Layer', ha='center', fontsize=12, fontweight='bold')

# Raspberry Pi
rpi_box = FancyBboxPatch((1.5, 6.5), 2, 1.5, boxstyle="round,pad=0.05", 
                         edgecolor='darkblue', facecolor='#4A90E2', linewidth=2)
ax.add_patch(rpi_box)
ax.text(2.5, 7.5, 'Raspberry Pi', ha='center', va='center', fontsize=10, fontweight='bold', color='white')
ax.text(2.5, 7.1, '(Main Controller)', ha='center', va='center', fontsize=8, color='white')

# YOLO Detection
yolo_box = FancyBboxPatch((4, 7.2), 1.8, 0.8, boxstyle="round,pad=0.05", 
                          edgecolor='purple', facecolor='#9B59B6', linewidth=1.5)
ax.add_patch(yolo_box)
ax.text(4.9, 7.6, 'YOLO', ha='center', va='center', fontsize=9, fontweight='bold', color='white')
ax.text(4.9, 7.3, 'Detection', ha='center', va='center', fontsize=8, color='white')

# Crowd Counting
count_box = FancyBboxPatch((6.2, 7.2), 1.8, 0.8, boxstyle="round,pad=0.05", 
                           edgecolor='orange', facecolor='#E67E22', linewidth=1.5)
ax.add_patch(count_box)
ax.text(7.1, 7.6, 'Crowd', ha='center', va='center', fontsize=9, fontweight='bold', color='white')
ax.text(7.1, 7.3, 'Counting', ha='center', va='center', fontsize=8, color='white')

# Alert Logic
alert_box = FancyBboxPatch((4, 6), 3.8, 0.8, boxstyle="round,pad=0.05", 
                           edgecolor='red', facecolor='#E74C3C', linewidth=1.5)
ax.add_patch(alert_box)
ax.text(5.9, 6.4, 'Alert Decision Logic', ha='center', va='center', fontsize=9, fontweight='bold', color='white')

# Output Layer
ax.text(5, 4.8, 'Output & Communication Layer', ha='center', fontsize=12, fontweight='bold')

# Local Outputs
lcd_box = FancyBboxPatch((0.5, 3), 1.8, 1, boxstyle="round,pad=0.05", 
                         edgecolor='cyan', facecolor='lightcyan', linewidth=2)
ax.add_patch(lcd_box)
ax.text(1.4, 3.7, 'LCD Display', ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(1.4, 3.3, '(Local View)', ha='center', va='center', fontsize=7)

buzzer_box = FancyBboxPatch((2.8, 3), 1.8, 1, boxstyle="round,pad=0.05", 
                            edgecolor='orange', facecolor='#FFE5CC', linewidth=2)
ax.add_patch(buzzer_box)
ax.text(3.7, 3.7, 'Buzzer', ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(3.7, 3.3, '(Local Alert)', ha='center', va='center', fontsize=7)

# Remote Outputs
gsm_box = FancyBboxPatch((5.4, 3), 1.8, 1, boxstyle="round,pad=0.05", 
                         edgecolor='red', facecolor='#FFCCCC', linewidth=2)
ax.add_patch(gsm_box)
ax.text(6.3, 3.7, 'GSM Module', ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(6.3, 3.3, '(SMS Alerts)', ha='center', va='center', fontsize=7)

cloud_box = FancyBboxPatch((7.7, 3), 1.8, 1, boxstyle="round,pad=0.05", 
                           edgecolor='gray', facecolor='lightgray', linewidth=2)
ax.add_patch(cloud_box)
ax.text(8.6, 3.7, 'ThingSpeak', ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(8.6, 3.3, '(Cloud)', ha='center', va='center', fontsize=7)

# Data Flow Arrows
# Camera to RPi
arrow1 = FancyArrowPatch((5, 9.5), (2.5, 8), arrowstyle='->', mutation_scale=20, 
                         linewidth=2, color='green')
ax.add_patch(arrow1)

# RPi to YOLO
arrow2 = FancyArrowPatch((3.5, 7.2), (4, 7.6), arrowstyle='->', mutation_scale=15, 
                         linewidth=1.5, color='blue')
ax.add_patch(arrow2)

# YOLO to Counting
arrow3 = FancyArrowPatch((5.8, 7.6), (6.2, 7.6), arrowstyle='->', mutation_scale=15, 
                         linewidth=1.5, color='purple')
ax.add_patch(arrow3)

# Counting to Alert Logic
arrow4 = FancyArrowPatch((6.5, 7.2), (6.5, 6.8), arrowstyle='->', mutation_scale=15, 
                         linewidth=1.5, color='orange')
ax.add_patch(arrow4)

# Alert Logic to outputs
arrow5 = FancyArrowPatch((4.5, 6), (1.4, 4), arrowstyle='->', mutation_scale=15, 
                         linewidth=1.5, color='cyan', linestyle='dashed')
ax.add_patch(arrow5)

arrow6 = FancyArrowPatch((5.2, 6), (3.7, 4), arrowstyle='->', mutation_scale=15, 
                         linewidth=1.5, color='orange', linestyle='dashed')
ax.add_patch(arrow6)

arrow7 = FancyArrowPatch((6.5, 6), (6.3, 4), arrowstyle='->', mutation_scale=15, 
                         linewidth=1.5, color='red', linestyle='dashed')
ax.add_patch(arrow7)

arrow8 = FancyArrowPatch((7.2, 6), (8.6, 4), arrowstyle='->', mutation_scale=15, 
                         linewidth=1.5, color='gray', linestyle='dashed')
ax.add_patch(arrow8)

# Legend
ax.text(0.5, 1.5, 'Data Flow:', fontsize=10, fontweight='bold')
ax.plot([0.5, 1.2], [1.2, 1.2], 'g-', linewidth=2)
ax.text(1.4, 1.2, 'Video Stream', fontsize=8, va='center')
ax.plot([0.5, 1.2], [0.9, 0.9], 'b-', linewidth=1.5)
ax.text(1.4, 0.9, 'Processing', fontsize=8, va='center')
ax.plot([0.5, 1.2], [0.6, 0.6], '--', linewidth=1.5, color='red')
ax.text(1.4, 0.6, 'Alert/Output', fontsize=8, va='center')

plt.tight_layout()
plt.savefig('system_architecture_diagram.png', dpi=300, bbox_inches='tight', facecolor='white')
print("Architecture diagram saved as 'system_architecture_diagram.png'")
plt.close()
