import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button

u_init = 25.0
theta_init = 45.0
g_init = 9.8


def get_motion_data(u, angle_deg, g):
    angle_rad = np.radians(angle_deg)
    t_flight = (2 * u * np.sin(angle_rad)) / g
    max_height = (u**2 * (np.sin(angle_rad) ** 2)) / (2 * g)
    horiz_range = (u**2 * np.sin(2 * angle_rad)) / g

    t = np.linspace(0, t_flight, 300)
    x = u * np.cos(angle_rad) * t
    y = u * np.sin(angle_rad) * t - 0.5 * g * (t**2)
    return x, y, t_flight, max_height, horiz_range


fig, ax = plt.subplots(figsize=(10, 6))
plt.subplots_adjust(left=0.1, bottom=0.32)

x, y, T, H, R = get_motion_data(u_init, theta_init, g_init)
(trajectory_line,) = ax.plot(x, y, linewidth=2.5, color="#1f77b4")

ax.set_title("Class 11 Projectile Motion Simulator", fontsize=14, fontweight="bold")
ax.set_xlabel("Horizontal Distance (m)", fontsize=11)
ax.set_ylabel("Vertical Height (m)", fontsize=11)
ax.set_xlim(0, max(100, R * 1.1))
ax.set_ylim(0, max(50, H * 1.2))
ax.grid(True, linestyle="--", alpha=0.6)

info_box = ax.text(
    0.03,
    0.92,
    f"Time of Flight (T): {T:.2f} s\nMax Height (H): {H:.2f} m\nRange (R): {R:.2f} m",
    transform=ax.transAxes,
    fontsize=10,
    verticalalignment="top",
    bbox=dict(boxstyle="round", facecolor="whitesmoke", alpha=0.9),
)

ax_u = plt.axes([0.18, 0.20, 0.65, 0.03])
ax_angle = plt.axes([0.18, 0.14, 0.65, 0.03])
ax_g = plt.axes([0.18, 0.08, 0.65, 0.03])

slider_u = Slider(ax_u, "Velocity u (m/s)", 5.0, 60.0, valinit=u_init)
slider_angle = Slider(ax_angle, "Angle (deg)", 1.0, 89.0, valinit=theta_init)
slider_g = Slider(ax_g, "Gravity g (m/s^2)", 1.6, 25.0, valinit=g_init)


def update_plot(val):
    x_new, y_new, t_new, h_new, r_new = get_motion_data(
        slider_u.val, slider_angle.val, slider_g.val
    )
    trajectory_line.set_data(x_new, y_new)
    ax.set_xlim(0, max(100, r_new * 1.1))
    ax.set_ylim(0, max(50, h_new * 1.2))
    info_box.set_text(
        f"Time of Flight (T): {t_new:.2f} s\nMax Height (H): {h_new:.2f} m\nRange (R): {r_new:.2f} m"
    )
    fig.canvas.draw_idle()


slider_u.on_changed(update_plot)
slider_angle.on_changed(update_plot)
slider_g.on_changed(update_plot)

ax_reset = plt.axes([0.8, 0.02, 0.1, 0.04])
reset_button = Button(ax_reset, "Reset", hovercolor="0.85")


def reset_sliders(event):
    slider_u.reset()
    slider_angle.reset()
    slider_g.reset()


reset_button.on_clicked(reset_sliders)

plt.show()
