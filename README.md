# 🎯 Interactive Projectile Motion Simulator

An interactive Python physics visualizer that models 2D projectile trajectories in real time. Adjust launch angle, initial velocity, gravity, and air resistance with live sliders to see how they affect maximum height, horizontal range, and time of flight.

![Projectile Motion Demo](assets/demo.gif)
<!-- Tip: Record a 10–15 second clip of you dragging the sliders, save it as assets/demo.gif, and commit it to your repo! -->

---

## ✨ Features
- **Real-Time Interactive Sliders:** Adjust initial speed ($v_0$), launch angle ($\theta$), and gravitational acceleration ($g$) on the fly.
- **Live Kinematic Readouts:** Automatically calculates and displays **Time of Flight**, **Maximum Height**, and **Horizontal Range**.
- **Animated Trajectory:** Smooth particle animation showing the path over time alongside key coordinate markers.
- **Ideal vs. Air Drag Comparison:** Toggle linear/quadratic air resistance to compare textbook kinematics with real-world motion.

---

## 🛠️ Tech Stack
- **Language:** Python 3.10+
- **Libraries:** `NumPy` (numerical calculations), `Matplotlib` (plotting, sliders, and `FuncAnimation`)

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone [https://github.com/your-username/projectile-motion-simulator.git](https://github.com/your-username/projectile-motion-simulator.git)
cd projectile-motion-simulator
