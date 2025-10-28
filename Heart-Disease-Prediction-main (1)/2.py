import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, ConnectionPatch

# Function to draw rounded rectangles
def draw_box(ax, x, y, width, height, text, color, fontsize=10):
    box = FancyBboxPatch(
        (x, y), width, height, boxstyle="round,pad=0.3", edgecolor="black", facecolor=color
    )
    ax.add_patch(box)
    ax.text(
        x + width / 2,
        y + height / 2,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        color="black",
        wrap=True,
    )

# Function to connect boxes with arrows
def connect_boxes(ax, start, end, arrowstyle="-|>", color="black"):
    start_x, start_y = start
    end_x, end_y = end
    con = ConnectionPatch(
        (start_x + 2.5, start_y - 0.1),  # Start at the center bottom of the starting box
        (end_x + 2.5, end_y + 2),  # End at the center top of the ending box
        coordsA="data", coordsB="data", arrowstyle=arrowstyle, color=color, lw=1.5
    )
    ax.add_patch(con)

# Create the figure and axis
fig, ax = plt.subplots(figsize=(14, 12))
ax.set_xlim(0, 16)
ax.set_ylim(-14, 12)
ax.axis("off")

# Define component positions with more spacing
positions = {
    "UI": (5.5, 9),
    "Input Data": (1, 6),
    "Dataset": (10, 6),
    "Preprocessing": (5.5, 3),
    "Feature Engineering": (5.5, 0),
    "Model Training": (5.5, -3),
    "Prediction": (5.5, -6),
}

# Draw architecture components
draw_box(ax, *positions["UI"], 5, 2, "User Interface\n(Streamlit App)", "lightgreen", fontsize=11)
draw_box(ax, *positions["Input Data"], 5, 2, "Input Data\n(Patient Info)", "lightblue", fontsize=11)
draw_box(ax, *positions["Dataset"], 5, 2, "Dataset (CSV)\n(Training Data)", "lightblue", fontsize=11)
draw_box(ax, *positions["Preprocessing"], 5, 2, "Data Preprocessing\n(Missing Values, Scaling)", "lightcoral", fontsize=11)
draw_box(ax, *positions["Feature Engineering"], 5, 2, "Feature Engineering\n(Feature Selection)", "gold", fontsize=11)
draw_box(ax, *positions["Model Training"], 5, 2, "Model Training\n(Random Forest, Logistic Regression)", "orange", fontsize=10)
draw_box(ax, *positions["Prediction"], 5, 2, "Prediction\n(Heart Disease Risk)", "lightpink", fontsize=11)

# Connect components with arrows
connect_boxes(ax, positions["UI"], positions["Input Data"])
connect_boxes(ax, positions["UI"], positions["Dataset"])
connect_boxes(ax, positions["Input Data"], positions["Preprocessing"])
connect_boxes(ax, positions["Dataset"], positions["Preprocessing"])
connect_boxes(ax, positions["Preprocessing"], positions["Feature Engineering"])
connect_boxes(ax, positions["Feature Engineering"], positions["Model Training"])
connect_boxes(ax, positions["Model Training"], positions["Prediction"])

# Add stage labels
ax.text(8, 10.5, "System Workflow", fontsize=14, ha="center", weight="bold")
ax.text(3.5, 7.5, "Patient Input", fontsize=10, ha="center")
ax.text(12, 7.5, "Historical Data", fontsize=10, ha="center")
ax.text(8, 4.5, "Data Processing Pipeline", fontsize=10, ha="center")
ax.text(8, -7.5, "Final Prediction", fontsize=10, ha="center")

# Adjust layout and show plot
plt.title("Heart Disease Prediction System Architecture", fontsize=16, weight="bold", pad=20)
plt.tight_layout()
plt.show()
