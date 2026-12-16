import matplotlib.pyplot as plt
import numpy as np

# Create time data (8 AM to 8 PM)
hours = np.arange(8, 21, 0.5)  # Every 30 minutes
time_labels = [f"{int(h)}:{'00' if h%1==0 else '30'}" for h in hours]

# Generate crowd count data
np.random.seed(42)
crowd_count = []

for h in hours:
    if 8 <= h < 10:  # Morning low
        count = np.random.uniform(2, 3.5)
    elif 10 <= h < 12:  # Mid-morning increase
        count = np.random.uniform(3.5, 5)
    elif 12 <= h < 13:  # Lunch peak
        count = np.random.uniform(7, 10)
    elif 13 <= h < 15:  # Early afternoon
        count = np.random.uniform(4, 6)
    elif 15 <= h < 17:  # Mid afternoon
        count = np.random.uniform(4.5, 5.5)
    elif 17 <= h < 18.5:  # Evening peak
        count = np.random.uniform(5.5, 7.5)
    else:  # Late evening
        count = np.random.uniform(2, 3.5)
    crowd_count.append(count)

crowd_count = np.array(crowd_count)

# Create the plot
fig, ax = plt.subplots(figsize=(12, 6))

# Plot the crowd count line
ax.plot(hours, crowd_count, 'b-', linewidth=2.5, label='Actual Count', marker='o', 
        markersize=4, markerfacecolor='blue', markeredgecolor='darkblue')

# Plot the threshold line
threshold = 5
ax.axhline(y=threshold, color='red', linestyle='--', linewidth=2, label='Safety Threshold')

# Fill areas where count exceeds threshold
ax.fill_between(hours, threshold, crowd_count, where=(crowd_count > threshold), 
                alpha=0.3, color='red', label='Overcrowding Alert Zone')

# Customize the plot
ax.set_xlabel('Time of Day', fontsize=12, fontweight='bold')
ax.set_ylabel('People Count', fontsize=12, fontweight='bold')
ax.set_title('Crowd Density Monitoring Over Time', fontsize=14, fontweight='bold', pad=20)

# Set x-axis ticks
tick_indices = np.arange(0, len(hours), 4)  # Every 2 hours
ax.set_xticks(hours[tick_indices])
ax.set_xticklabels([time_labels[i] for i in tick_indices], rotation=45, ha='right')

# Set y-axis
ax.set_ylim(0, 12)
ax.set_yticks(np.arange(0, 13, 2))

# Add grid
ax.grid(True, alpha=0.3, linestyle=':', linewidth=0.8)

# Add legend
ax.legend(loc='upper left', fontsize=10, framealpha=0.9)

# Add annotations for peak times
peak_lunch_idx = np.argmax(crowd_count[:13])
ax.annotate('Lunch Peak', xy=(hours[peak_lunch_idx], crowd_count[peak_lunch_idx]), 
            xytext=(hours[peak_lunch_idx]-1, crowd_count[peak_lunch_idx]+1.5),
            arrowprops=dict(arrowstyle='->', color='red', lw=1.5),
            fontsize=10, color='red', fontweight='bold')

# Add threshold value annotation
ax.text(hours[-1], threshold+0.3, f'Threshold = {threshold}', 
        fontsize=10, color='red', ha='right', fontweight='bold')

# Tight layout
plt.tight_layout()

# Save the figure
plt.savefig('gpehas_performance_plot.png', dpi=300, bbox_inches='tight', facecolor='white')
print("GPEHAS performance plot saved as 'gpehas_performance_plot.png'")
plt.close()
