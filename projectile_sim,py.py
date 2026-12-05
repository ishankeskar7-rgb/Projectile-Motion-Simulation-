import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button

# Initial parameters (Class 11 standard values)
u_init = 25.0      # Initial velocity (m/s)
theta_init = 45.0  # Launch angle (degrees)
g_init = 9.8       # Acceleration due to gravity (m/s^2)

def calculate_trajectory(u, theta_deg, g):
    theta = np.radians(theta_deg)
    
    # Class 11 Projectile Formulas
    t_flight = (2 * u * np.sin(theta)) / g
    max_height = (u**2 * (np.sin(theta)**2)) / (2 * g)
    horiz_range = (u**2 * np.sin(2 * theta)) / g
    
    # Generate trajectory points
    t = np.linspace(0, t_flight, num=300)
    x = u * np.cos(theta) * t
    y = u * np.sin(theta) * t - 0.5 * g * t**2
    
    return x, y, t_flight, max_height, horiz_range

# Set up the figure and axis
fig, ax = plt.subplots(figsize=(10, 6))
plt.subplots_adjust(left=0.1, bottom=0.32)

x, y, T, H, R = calculate_trajectory(u_init, theta_init, g_init)
line, = ax.plot(x, y, lw=2.5, color='#1f77b4', label='Trajectory')

# Plot formatting
ax.set_title("Class 11 Projectile Motion Simulator", fontsize=14, fontweight='bold')
ax.set_xlabel("Horizontal Distance / Range (m)", fontsize=11)
ax.set_ylabel("Vertical Height (m)", fontsize=11)
ax.set_xlim(0, 100)
ax.set_ylim(0, 50)
ax.grid(True, linestyle='--', alpha=0.6)

# Display calculated physics metrics on the graph
stats_text = ax.text(
    0.03, 0.92,
    f"Time of Flight (T): {T:.2f} s\nMax Height (H): {H:.2f} m\nRange (R): {R:.2f} m",
    transform=ax.transAxes,
    fontsize=10,
    verticalalignment='top',
    bbox=dict(boxstyle='round', facecolor='whitesmoke', alpha=0.9)
)

# Create interactive sliders
ax_u = plt.axes([0.18, 0.20, 0.65, 0.03])
ax_theta = plt.axes([0.18, 0.14, 0.65, 0.03])
ax_g = plt.axes([0.18, 0.08, 0.65, 0.03])

slider_u = Slider(ax_u, 'Velocity u (m/s)', 5.0, 60.0, valinit=u_init)
slider_theta = Slider(ax_theta, 'Angle θ (deg)', 1.0, 89.0, valinit=theta_init)
slider_g = Slider(ax_g, 'Gravity g (m/s²)', 1.6, 25.0, valinit=g_init)

# Update function when sliders move
def update(val):
    u = slider_u.val
    theta = slider_theta.val
    g = slider_g.val
    
    x, y, T, H, R = calculate_trajectory(u, theta, g)
    line.set_data(x, y)
    
    # Dynamically adjust axes if projectile goes out of bounds
    ax.set_xlim(0, max(100, R * 1.1))
    ax.set_ylim(0, max(50, H * 1.2))
    
    stats_text.set_text(
        f"Time of Flight (T): {T:.2f} s\nMax Height (H): {H:.2f} m\nRange (R): {R:.2f} m"
    )
    fig.canvas.draw_idle()

slider_u.on_changed(update)
slider_theta.on_changed(update)
slider_g.on_changed(update)

# Reset button
ax_reset = plt.axes([0.8, 0.02, 0.1, 0.04])
button_reset = Button(ax_reset, 'Reset', hovercolor='0.85')

def reset(event):
    slider_u.reset()
    slider_theta.reset()
    slider_g.reset()

button_reset.on_clicked(reset)

plt.show()
