# Physics Visualizer

A Python program that solves and animates a vertical motion problem. Physics 1 course project, Ho Chi Minh City University of Technology (HCMUT).

## Problem

From a height of 20 m, object A is thrown vertically with initial velocity v₀ while object B is released from rest at the same moment. Ignoring air resistance, find v₀ so that A lands 2 seconds after B, and plot the motion. Take g = 10 m/s².

## Method

The equations are solved symbolically with SymPy, with Δt the difference in landing time:

- Object B: `h = ½·g·t_B²`
- Landing times: `t_A = t_B + Δt`
- Object A: `h + v₀·t_A = ½·g·t_A²`

The program then shows a height-time graph, followed by an animation of both objects.

## Usage

```bash
pip install numpy sympy matplotlib
python physics_visualizer.py
```

Enter `g`, `h` and the landing time difference when prompted. Close the graph window to start the animation.

For the problem above (`10`, `20`, `2`), the results are t_B = 2 s, t_A = 4 s and **v₀ = 15 m/s**.
