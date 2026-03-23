"""
Decision Tree on Paper
Assignment Date: 12-03-2026
Description: Draw a decision tree predicting whether you should
play outside. Generates a visual decision tree image.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


def draw_decision_tree():
    """Draw a visual decision tree for 'Should you play outside?'"""

    fig, ax = plt.subplots(figsize=(18, 14))
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 14)
    ax.axis('off')
    fig.patch.set_facecolor('#f8f9fa')

    # Title
    ax.text(9, 13.5, "🌳 Decision Tree: Should You Play Outside? 🌳",
            ha='center', va='center', fontsize=20, fontweight='bold',
            color='#2c3e50')

    # Helper function to draw nodes
    def draw_node(x, y, text, color, width=2.8, height=0.8):
        box = mpatches.FancyBboxPatch(
            (x - width/2, y - height/2), width, height,
            boxstyle="round,pad=0.1", facecolor=color,
            edgecolor='#34495e', linewidth=2, alpha=0.9
        )
        ax.add_patch(box)
        ax.text(x, y, text, ha='center', va='center',
                fontsize=10, fontweight='bold', color='white',
                wrap=True)

    def draw_leaf(x, y, text, color):
        box = mpatches.FancyBboxPatch(
            (x - 1.3, y - 0.5), 2.6, 1.0,
            boxstyle="round,pad=0.15", facecolor=color,
            edgecolor='#34495e', linewidth=2.5, alpha=0.95
        )
        ax.add_patch(box)
        ax.text(x, y, text, ha='center', va='center',
                fontsize=9, fontweight='bold', color='white')

    def draw_arrow(x1, y1, x2, y2, label, label_side='left'):
        ax.annotate('', xy=(x2, y2 + 0.4), xytext=(x1, y1 - 0.4),
                    arrowprops=dict(arrowstyle='->', color='#34495e',
                                   lw=2, connectionstyle='arc3,rad=0'))
        if label_side == 'left':
            offset_x = -0.3
        else:
            offset_x = 0.3
        mid_x = (x1 + x2) / 2 + offset_x
        mid_y = (y1 + y2) / 2
        ax.text(mid_x, mid_y, label, ha='center', va='center',
                fontsize=9, color='#e74c3c', fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.2', facecolor='#fff3cd',
                         edgecolor='#ffc107', alpha=0.9))

    # Level 0: Root - Weather
    draw_node(9, 12, "☁️ What's the Weather?", '#3498db')

    # Level 1 branches
    draw_arrow(9, 12, 3, 10, "Sunny ☀️", 'left')
    draw_arrow(9, 12, 9, 10, "Rainy 🌧️", 'left')
    draw_arrow(9, 12, 15, 10, "Windy 💨", 'right')

    # Level 1: Sunny → Temperature
    draw_node(3, 10, "🌡️ Temperature?", '#e67e22')

    # Level 1: Rainy → Umbrella?
    draw_node(9, 10, "☂️ Have Umbrella?", '#e67e22')

    # Level 1: Windy → How Windy?
    draw_node(15, 10, "💨 How Strong?", '#e67e22')

    # Level 2: Sunny + Hot
    draw_arrow(3, 10, 1.5, 8, "Hot >35°C", 'left')
    draw_node(1.5, 8, "💧 Hydrated?", '#9b59b6')

    # Level 2: Sunny + Mild
    draw_arrow(3, 10, 4.5, 8, "Mild 20-35°C", 'right')
    draw_leaf(4.5, 8, "✅ YES!\nPlay Outside!", '#27ae60')

    # Level 2: Rainy + Umbrella Yes
    draw_arrow(9, 10, 7.5, 8, "Yes ✅", 'left')
    draw_node(7.5, 8, "⚡ Thunder?", '#9b59b6')

    # Level 2: Rainy + Umbrella No
    draw_arrow(9, 10, 10.5, 8, "No ❌", 'right')
    draw_leaf(10.5, 8, "❌ NO!\nStay Inside", '#e74c3c')

    # Level 2: Windy + Light
    draw_arrow(15, 10, 13.5, 8, "Light 🍃", 'left')
    draw_leaf(13.5, 8, "✅ YES!\nFly a Kite!", '#27ae60')

    # Level 2: Windy + Strong
    draw_arrow(15, 10, 16.5, 8, "Strong 🌪️", 'right')
    draw_leaf(16.5, 8, "❌ NO!\nToo Dangerous", '#e74c3c')

    # Level 3: Hot + Hydrated Yes
    draw_arrow(1.5, 8, 0.5, 6, "Yes 💧", 'left')
    draw_leaf(0.5, 6, "✅ YES!\nPlay + Water", '#27ae60')

    # Level 3: Hot + Hydrated No
    draw_arrow(1.5, 8, 2.5, 6, "No 🏜️", 'right')
    draw_leaf(2.5, 6, "❌ NO!\nRisk of Heat\nStroke", '#e74c3c')

    # Level 3: Thunder Yes
    draw_arrow(7.5, 8, 6.5, 6, "Yes ⚡", 'left')
    draw_leaf(6.5, 6, "❌ NO!\nDangerous!", '#e74c3c')

    # Level 3: Thunder No
    draw_arrow(7.5, 8, 8.5, 6, "No 🌧️", 'right')
    draw_leaf(8.5, 6, "✅ YES!\nPlay in Rain!", '#27ae60')

    # Legend
    legend_y = 4.2
    ax.text(9, legend_y, "── Decision Tree Legend ──", ha='center',
            fontsize=13, fontweight='bold', color='#2c3e50')

    legend_items = [
        ("🔵 Blue", "Question / Decision Node", '#3498db'),
        ("🟠 Orange", "Sub-Question Node", '#e67e22'),
        ("🟣 Purple", "Final Question Node", '#9b59b6'),
        ("🟢 Green", "YES - Go Play!", '#27ae60'),
        ("🔴 Red", "NO - Stay Inside!", '#e74c3c'),
    ]
    for i, (icon, desc, color) in enumerate(legend_items):
        y_pos = legend_y - 0.6 - i * 0.45
        box = mpatches.FancyBboxPatch(
            (5, y_pos - 0.15), 0.5, 0.3,
            boxstyle="round,pad=0.05", facecolor=color, alpha=0.8
        )
        ax.add_patch(box)
        ax.text(5.8, y_pos, f"{icon} — {desc}", ha='left', va='center',
                fontsize=9, color='#2c3e50')

    plt.tight_layout()
    plt.savefig('decision_tree.png', dpi=200, bbox_inches='tight',
                facecolor='#f8f9fa')
    plt.close()
    print("   ✅ Decision tree saved as 'decision_tree.png'")


def print_text_tree():
    """Print a text representation of the decision tree."""
    print("""
   🌳 DECISION TREE: Should You Play Outside?
   ════════════════════════════════════════════

   Weather?
   ├── ☀️ Sunny
   │   └── Temperature?
   │       ├── 🔥 Hot (>35°C)
   │       │   └── Hydrated?
   │       │       ├── 💧 Yes → ✅ PLAY (with water breaks)
   │       │       └── 🏜️ No → ❌ STAY INSIDE (heat stroke risk)
   │       └── 🌤️ Mild (20-35°C) → ✅ PLAY OUTSIDE!
   │
   ├── 🌧️ Rainy
   │   └── Have Umbrella?
   │       ├── ✅ Yes
   │       │   └── Thunder?
   │       │       ├── ⚡ Yes → ❌ STAY INSIDE (dangerous)
   │       │       └── 🌧️ No → ✅ PLAY IN RAIN!
   │       └── ❌ No → ❌ STAY INSIDE
   │
   └── 💨 Windy
       └── Wind Strength?
           ├── 🍃 Light → ✅ PLAY (fly a kite!)
           └── 🌪️ Strong → ❌ STAY INSIDE (too dangerous)
    """)


def main():
    print("=" * 65)
    print("       🌳  DECISION TREE ON PAPER  🌳")
    print("=" * 65)

    # Print text tree
    print_text_tree()

    # Generate visual tree
    print("   🎨 Generating visual decision tree...")
    draw_decision_tree()

    print(f"""
{'=' * 65}
   📋 HOW DECISION TREES WORK:

   • Start at the ROOT node (top question)
   • Follow branches based on conditions
   • Each INTERNAL NODE asks a question
   • Each LEAF NODE gives the final decision
   • The path from root to leaf = set of rules

   Real ML decision trees work the same way but:
   • Automatically learn the best questions from data
   • Use metrics like Gini Impurity or Information Gain
   • Can handle hundreds of features and conditions
{'=' * 65}
    """)


if __name__ == "__main__":
    main()
