import numpy as np
import tkinter as tk
from tkinter import messagebox, filedialog
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import re

# Set the Matplotlib backend to TkAgg
mpl.use('TkAgg')

def chebyshev_polynomial(degree, t):
    """
    Calculate the Chebyshev polynomial of the first kind.

    Parameters:
    degree (int): The degree of the polynomial.
    t (float): The point to evaluate the polynomial at.

    Returns:
    float: The value of the Chebyshev polynomial at point t.
    """
    coefficients = [0] * degree + [1]
    return np.polynomial.chebyshev.chebval(t, coefficients)

def on_closing():
    """
    Handle the cleanup process when the window is closed.
    """
    plt.close('all')
    root.destroy()

def convert_exponentiation(expression):
    """
    Convert '^' to '**' for exponentiation in mathematical expressions.

    Parameters:
    expression (str): The input mathematical expression.

    Returns:
    str: The converted expression.
    """
    return re.sub(r'(\w+)\^(\d+)', r'\1**\2', expression)

def update_plot(val=None):
    """
    Update the plot with the current function and parameters.
    """
    function_first_text = function_entry_first.get()
    function_second_text = function_entry_second.get()
    func_first = eval(f"lambda t, s: {convert_exponentiation(function_first_text)}")
    func_second = eval(f"lambda t, s: {convert_exponentiation(function_second_text)}")
    s_value = s_scale.get()
    xmin, xmax = xmin_slidervar.get(), xmax_slidervar.get()
    ymin, ymax = ymin_slidervar.get(), ymax_slidervar.get()
    display_axes = axes_var.get()
    display_bbox = bbox_var.get()
    precision = int(precision_entry.get())

    T = np.linspace(-1, 1, precision)
    x_values = func_first(T, s_value)
    y_values = func_second(T, s_value)

    ax.clear()
    if display_axes:
        ax.axhline(0, color='black', linewidth=0.5)
        ax.axvline(0, color='black', linewidth=0.5)

    ax.set_xlim([xmin, xmax])
    ax.set_ylim([ymin, ymax])

    if display_bbox:
        ax.axis('on')
    else:
        ax.axis('off')

    ax.plot(x_values, y_values, color=color_var.get())
    canvas.draw()

def update_canvas_size():
    """
    Update the size of the canvas based on user input.
    """
    new_width = int(canvas_width_entry.get())
    new_height = int(canvas_height_entry.get())
    canvas.get_tk_widget().config(width=new_width, height=new_height)
    fig.set_size_inches(new_width / fig.dpi, new_height / fig.dpi)
    canvas.draw()

# Initialize the main window
root = tk.Tk()
root.title("Parametric Plotter (with a parameter)")
root.protocol("WM_DELETE_WINDOW", on_closing)

# Initialize Matplotlib figure and axes
fig, ax = plt.subplots()
plt.tight_layout()

# Function input
tk.Label(root, text="First component").grid(row=0, column=0)
function_entry_first = tk.Entry(root, width=25)
function_entry_first.grid(row=0, column=1)
function_entry_first.insert(tk.END, 't')

tk.Label(root, text="Second component").grid(row=0, column=2)
function_entry_second = tk.Entry(root, width=25)
function_entry_second.grid(row=0, column=3)
function_entry_second.insert(tk.END, 't^2')

# s value slider
tk.Label(root, text="Value of s").grid(row=1, column=0)
s_scale = tk.Scale(root, from_=-2, to=2, orient=tk.HORIZONTAL, resolution=0.01, command=update_plot, length=300)
s_scale.set(0)
s_scale.grid(row=1, column=1, columnspan=3)

# Display options
axes_var = tk.BooleanVar()
tk.Checkbutton(root, text="Display Axes", variable=axes_var).grid(row=2, column=0)
bbox_var = tk.BooleanVar()
tk.Checkbutton(root, text="Display Bounding Box", variable=bbox_var).grid(row=2, column=1)

# Precision input
tk.Label(root, text="Precision (# points)").grid(row=2, column=2)
precision_entry = tk.Entry(root, width=8)
precision_entry.grid(row=2, column=3)
precision_entry.insert(tk.END, '500')

# Sliders for x and y ranges
xmin_slidervar, xmax_slidervar = tk.DoubleVar(), tk.DoubleVar()
ymin_slidervar, ymax_slidervar = tk.DoubleVar(), tk.DoubleVar()

tk.Label(root, text="xmin:").grid(row=3, column=0)
xmin_slider = tk.Scale(root, variable=xmin_slidervar, from_=-2, to=2, orient=tk.HORIZONTAL, resolution=0.01, length=300)
xmin_slider.set(-1)
xmin_slider.grid(row=3, column=1)

tk.Label(root, text="xmax:").grid(row=3, column=2)
xmax_slider = tk.Scale(root, variable=xmax_slidervar, from_=-2, to=2, orient=tk.HORIZONTAL, resolution=0.01, length=300)
xmax_slider.set(1)
xmax_slider.grid(row=3, column=3)

tk.Label(root, text="ymin:").grid(row=4, column=0)
ymin_slider = tk.Scale(root, variable=ymin_slidervar, from_=-2, to=2, orient=tk.HORIZONTAL, resolution=0.01, length=300)
ymin_slider.set(-1)
ymin_slider.grid(row=4, column=1)

tk.Label(root, text="ymax:").grid(row=4, column=2)
ymax_slider = tk.Scale(root, variable=ymax_slidervar, from_=-2, to=2, orient=tk.HORIZONTAL, resolution=0.01, length=300)
ymax_slider.set(1)
ymax_slider.grid(row=4, column=3)

# Plot color selection
tk.Label(root, text="Choose plot color:").grid(row=5, column=0)
color_var = tk.StringVar(value='black')
color_menu = tk.OptionMenu(root, color_var, 'black', 'red', 'green', 'blue', 'yellow')
color_menu.grid(row=5, column=1)

# Canvas size input
tk.Label(root, text="Canvas Width:").grid(row=6, column=0)
canvas_width_entry = tk.Entry(root, width=8)
canvas_width_entry.grid(row=6, column=1)
canvas_width_entry.insert(tk.END, '800')

tk.Label(root, text="Canvas Height:").grid(row=6, column=2)
canvas_height_entry = tk.Entry(root, width=8)
canvas_height_entry.grid(row=6, column=3)
canvas_height_entry.insert(tk.END, '600')

# Update canvas size button
tk.Button(root, text="Update Canvas Size", command=update_canvas_size).grid(row=6, column=4)

# Draw button
tk.Button(root, text="Draw", command=update_plot).grid(row=7, column=3, columnspan=2)

# Matplotlib canvas and toolbar
canvas = FigureCanvasTkAgg(fig, root)
canvas.get_tk_widget().grid(row=9, column=0, columnspan=5)

toolbar_frame = tk.Frame(root)
toolbar_frame.grid(row=10, column=0, columnspan=5)
NavigationToolbar2Tk(canvas, toolbar_frame)
canvas.draw()

# Start the Tkinter main loop
root.mainloop()
