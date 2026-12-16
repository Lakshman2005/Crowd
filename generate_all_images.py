import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, BoxStyle

# --- Utility Function for Boxes ---
def draw_box(ax, x, y, width, height, text, color='lightblue', fontsize=10):
    box = FancyBboxPatch((x, y), width, height, boxstyle="round,pad=0.1", 
                         edgecolor='black', facecolor=color, linewidth=1.5)
    ax.add_patch(box)
    ax.text(x + width/2, y + height/2, text, ha='center', va='center', fontsize=fontsize, fontweight='bold', wrap=True)

# --- 1. Intro Concept (Camera -> Pi -> Cloud) ---
def generate_intro_concept():
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis('off')

    draw_box(ax, 0.5, 1.5, 2, 1, "CCTV Camera\n(Input)", color='#e6ffe6')
    draw_box(ax, 4, 1.5, 2, 1, "Raspberry Pi\n(Edge)", color='#e6f2ff')
    draw_box(ax, 7.5, 1.5, 2, 1, "Cloud\n(Dashboard)", color='#ffe6e6')

    # Arrows
    ax.add_patch(FancyArrowPatch((2.6, 2), (3.9, 2), arrowstyle='->', mutation_scale=20, lw=2))
    ax.add_patch(FancyArrowPatch((6.1, 2), (7.4, 2), arrowstyle='->', mutation_scale=20, lw=2))
    
    plt.tight_layout()
    plt.savefig('intro_concept.png', dpi=300, bbox_inches='tight')
    plt.close()

# --- 2. Edge vs Cloud Comparison ---
def generate_intro_edge():
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    # Title 1
    ax.text(0, 5.5, "Legacy Approach (Cloud Processing):", fontsize=12, fontweight='bold')
    draw_box(ax, 0.5, 4.5, 2, 0.8, "Camera", color='lightgray')
    draw_box(ax, 7.5, 4.5, 2, 0.8, "Cloud Server\n(Processing)", color='lightgray')
    # Big thick arrow: Raw Video
    ax.add_patch(FancyArrowPatch((2.6, 4.9), (7.4, 4.9), arrowstyle='->', mutation_scale=20, lw=3, color='gray'))
    ax.text(5, 5.1, "High Bandwidth (Raw Video)", ha='center', fontsize=9)

    # Title 2
    ax.text(0, 3, "Proposed Approach (Edge Processing):", fontsize=12, fontweight='bold')
    draw_box(ax, 0.5, 1.5, 2, 0.8, "Camera", color='#e6ffe6')
    draw_box(ax, 4, 1.5, 2, 0.8, "Edge Device\n(Processing)", color='#e6f2ff')
    draw_box(ax, 7.5, 1.5, 2, 0.8, "Cloud\n(Logging)", color='#ffe6e6')
    
    # Arrows
    ax.add_patch(FancyArrowPatch((2.6, 1.9), (3.9, 1.9), arrowstyle='->', mutation_scale=20, lw=3, color='black'))
    ax.text(3.25, 2.1, "Raw Video", ha='center', fontsize=8)
    
    ax.add_patch(FancyArrowPatch((6.1, 1.9), (7.4, 1.9), arrowstyle='->', mutation_scale=15, lw=1.5, color='blue', linestyle='dashed'))
    ax.text(6.75, 2.1, "Low Bandwidth\n(Alerts Only)", ha='center', fontsize=8, color='blue')

    plt.tight_layout()
    plt.savefig('intro_edge.png', dpi=300, bbox_inches='tight')
    plt.close()


# --- 3. Algorithm Flowchart ---
def generate_flowchart():
    fig, ax = plt.subplots(figsize=(6, 8))
    ax.set_xlim(-1, 6)
    ax.set_ylim(-1, 10)
    ax.axis('off')

    # Vertical Flow
    y_pos = 9
    step = 1.3
    
    draw_box(ax, 2, y_pos, 2, 0.8, "Start", color='lightgreen')
    ax.add_patch(FancyArrowPatch((3, y_pos), (3, y_pos-step+0.8), arrowstyle='->', mutation_scale=15, lw=1.5))
    y_pos -= step
    
    draw_box(ax, 2, y_pos, 2, 0.8, "Input Video Frame", color='white')
    ax.add_patch(FancyArrowPatch((3, y_pos), (3, y_pos-step+0.8), arrowstyle='->', mutation_scale=15, lw=1.5))
    y_pos -= step
    
    draw_box(ax, 2, y_pos, 2, 0.8, "Image Pre-processing\n(Resize 640x640)", color='white')
    ax.add_patch(FancyArrowPatch((3, y_pos), (3, y_pos-step+0.8), arrowstyle='->', mutation_scale=15, lw=1.5))
    y_pos -= step
    
    draw_box(ax, 2, y_pos, 2, 0.8, "YOLOv8n Inference", color='#e6f2ff')
    ax.add_patch(FancyArrowPatch((3, y_pos), (3, y_pos-step+0.8), arrowstyle='->', mutation_scale=15, lw=1.5))
    y_pos -= step

    draw_box(ax, 2, y_pos, 2, 0.8, "Filter Class 'Person'", color='white')
    ax.add_patch(FancyArrowPatch((3, y_pos), (3, y_pos-step+0.8), arrowstyle='->', mutation_scale=15, lw=1.5))
    y_pos -= step
    
    draw_box(ax, 2, y_pos, 2, 0.8, "Count > Threshold?", color='#fff9e6')
    
    # Diamond Logic (Yes/No)
    # Yes -> Left
    ax.add_patch(FancyArrowPatch((2, y_pos+0.4), (1, y_pos+0.4), arrowstyle='->', mutation_scale=15, lw=1.5))
    draw_box(ax, -0.6, y_pos, 1.6, 0.8, "Trigger Alarm\n(GPIO Output)", color='#ffe6e6')
    ax.text(1.5, y_pos+0.5, "Yes", fontsize=8)
    # No -> Down
    ax.add_patch(FancyArrowPatch((3, y_pos), (3, y_pos-step+0.8), arrowstyle='->', mutation_scale=15, lw=1.5))
    ax.text(3.1, y_pos-0.2, "No", fontsize=8)
    
    y_pos -= step
    draw_box(ax, 2, y_pos, 2, 0.8, "Log Data to Cloud", color='white')
    
    # Connect Alarm back to Log
    # Draw line from Alarm box down and right
    ax.add_patch(FancyArrowPatch((0.2, y_pos+1.3), (0.2, y_pos+0.4), arrowstyle='-', lw=1.5)) # Down
    ax.add_patch(FancyArrowPatch((0.2, y_pos+0.4), (2, y_pos+0.4), arrowstyle='->', mutation_scale=15, lw=1.5)) # Right to Log
    
    ax.add_patch(FancyArrowPatch((3, y_pos), (3, y_pos-step+0.8), arrowstyle='->', mutation_scale=15, lw=1.5))
    y_pos -= step
    draw_box(ax, 2, y_pos, 2, 0.8, "End / Next Frame", color='lightgreen')

    plt.tight_layout()
    plt.savefig('algorithm_flowchart.png', dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    generate_intro_concept()
    print("Generated intro_concept.png")
    generate_intro_edge()
    print("Generated intro_edge.png")
    generate_flowchart()
    print("Generated algorithm_flowchart.png")
