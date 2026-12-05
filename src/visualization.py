"""
visualizations.py
-----------------
This file contains reusable chart styling and labeling functions.
Instead of writing messy 'for loops' and repeating theme settings in every 
notebook cell, we write the logic here once and call it whenever we need it.
"""

import matplotlib.pyplot as plt
import seaborn as sns

def setup_theme_and_figure(rows=1, cols=1, figsize=(16, 8)):
    """
    Sets the global chart theme and creates the canvas (figure and axes).
    This replaces the repetitive sns.set_theme() and plt.subplots() code.
    """
    sns.set_theme(style='ticks')
    fig, ax = plt.subplots(rows, cols, figsize=figsize)
    return fig, ax

def add_horiz_bar_labels(ax, data, value_col, label_col, multiplier=1.02, prefix='', suffix='', decimals=2):
    """
    Automatically adds text labels to the end of horizontal bar charts.
    Replaces the messy 4-line 'for loop' used to calculate coordinates and text.
    
    Parameters:
    - ax: The specific axis to draw on (e.g., ax[0] or ax[1])
    - data: The dataframe being plotted
    - value_col: The column used for the bar length (x-axis)
    - label_col: The column containing the text we want to display
    """
    for i in range(len(data)):
        # Calculate where the text should sit (just past the end of the bar)
        x_tip = data[value_col].iloc[i] * multiplier
        # Format the text exactly how we want it
        label = f"{prefix}{data[label_col].iloc[i]:,.{decimals}f}{suffix}"
        # Draw the text
        ax.text(x_tip, i, label, va='center', fontsize=9)

def add_line_chart_labels(ax, data, y_col, label_col, y_multiplier=1.02, suffix=''):
    """
    Automatically adds percentage/change labels above the points on a line chart.
    Replaces the messy 'for loop' used for line chart annotations.
    """
    for i in range(len(data)):
        x_pos = i  # X position based on the row index
        y_tip = data[y_col].iloc[i] * y_multiplier
        label = f"{data[label_col].iloc[i]}{suffix}"
        ax.text(x_pos, y_tip, label, ha='center', va='bottom', fontsize=9)