# Inverted Pendulum Simulation with PD Control

This project simulates an inverted pendulum using Python
This is a simple model I created for learning purposes.

It compares two cases:

- No control
- PD control



## Features

- Simulates an inverted pendulum
- Compares no control and PD control
- Saves simulation data as CSV files
- Plots angle over time
- Shows animation of the pendulum motion

## Physical Model

The simplified inverted pendulum equation is:

$$
\ddot{\theta} = \frac{g}{L}\sin(\theta) + u
$$

where:

- $\theta$ is the angle from the upright position
- $g$ is gravitational acceleration
- $L$ is the pendulum length
- $u$ is the control input

For PD control, the control input is:

$$
u = -K_p\theta - K_d\dot{\theta}
$$



Result

Without control, the pendulum falls away from the upright position.

With PD control, the pendulum returns close to the upright position.


How to Run

Run the simulation

python main.py


What I Learned

How to model a physical system with a differential equation
How to simulate motion using Python


