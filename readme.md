# Projectile Motion Simulator

Interactive simulation comparing projectile trajectories **with** and **without** air resistance, built with Python.

## Physics

### Without Air Resistance (Analytical Solution)

The trajectory follows a parabola:

$$y(x) = x \tan\theta - \frac{g x^2}{2 v_0^2 \cos^2\theta}$$

The equations of motion decouple:
- $\ddot{x} = 0$ (constant horizontal velocity)
- $\ddot{y} = -g$ (free fall)

Range: $R = \frac{v_0^2 \sin(2\theta)}{g}$

### With Air Resistance (Numerical Solution)

Quadratic drag force opposes the velocity:

$$\vec{F}_{\text{drag}} = -\frac{1}{2} \rho C_d A \, |\vec{v}|^2 \, \hat{v}$$

With $b = \frac{1}{2} \rho C_d A$, the equations of motion become:

- $\ddot{x} = -\frac{b}{m} |\vec{v}| \, \dot{x}$
- $\ddot{y} = -g - \frac{b}{m} |\vec{v}| \, \dot{y}$

where $|\vec{v}| = \sqrt{\dot{x}^2 + \dot{y}^2}$.

These equations are **coupled** and **nonlinear** (through $|\vec{v}|$), so no closed-form solution exists. We solve them numerically using `scipy.integrate.solve_ivp` by rewriting as a first-order system:

$$\frac{d}{dt} \begin{pmatrix} x \\ y \\ v_x \\ v_y \end{pmatrix} = \begin{pmatrix} v_x \\ v_y \\ -(b/m)|\vec{v}|\,v_x \\ -g - (b/m)|\vec{v}|\,v_y \end{pmatrix}$$

### Key Physical Insight

The drag trajectory is **asymmetric** — it falls more steeply than it rises, because the projectile loses kinetic energy throughout the flight. Without drag, the parabola is perfectly symmetric about its apex.

## Features

- Real-time animated trajectories for both cases
- Interactive sliders for initial velocity ($v_0$), launch angle ($\theta$), and mass ($m$)
- "New Throw" button to restart the simulation
- Automatic ground detection via `solve_ivp` event system
- Independent ball tracking: faster ball freezes at landing while slower ball continues

## Parameters

| Parameter | Symbol | Default | Unit |
|-----------|--------|---------|------|
| Initial velocity | $v_0$ | 10 | m/s |
| Launch angle | $\theta$ | 45 | ° |
| Gravitational acceleration | $g$ | 9.81 | m/s² |
| Air density | $\rho$ | 1.225 | kg/m³ |
| Drag coefficient | $C_d$ | 0.47 | — |
| Cross-sectional area | $A$ | 0.01 | m² |
| Mass | $m$ | 0.1 | kg |

$C_d = 0.47$ corresponds to a smooth sphere. $\rho = 1.225$ kg/m³ is standard sea-level air density.

## Requirements

- Python 3.10+
- NumPy
- SciPy
- Matplotlib

## Installation

```bash
git clone https://github.com/axiominvariance/projectile-simulation.git
cd projectile-simulation
python -m venv venv
source venv/bin/activate
pip install numpy scipy matplotlib
```

## Usage

```bash
python main.py
```

Use the sliders to adjust parameters and click "New Throw" to relaunch.

## Project Structure

```
projectile-simulation/
├── main.py          # Simulation and animation
├── README.md        # This file
└── requirements.txt # Dependencies
```

## How It Works

1. **No-drag trajectory**: Solved analytically using the standard kinematic equations.
2. **Drag trajectory**: Solved numerically with `scipy.integrate.solve_ivp` (Runge-Kutta 4/5) as a system of four coupled first-order ODEs.
3. **Ground detection**: The `events` parameter of `solve_ivp` monitors the y-coordinate and terminates integration when $y = 0$ with $\dot{y} < 0$ (i.e., on the way down).
4. **Animation**: `matplotlib.animation.FuncAnimation` draws both trajectories frame by frame, with independent clamping so each ball freezes at its landing point.

## Context

This project was developed independently, outside of university coursework, as part of a self-directed computational physics portfolio. It demonstrates numerical ODE solving, event detection, and interactive scientific visualization with Python.

## License

MIT
