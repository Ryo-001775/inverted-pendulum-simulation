import math 
import csv
import matplotlib.pyplot as plt
import matplotlib.animation as animation


#parameters
g = 9.8
L = 1.0
dt = 0.01
T = 5.0


kp = 20.0
kd = 5.0


def simulate(control=True) :
    

    theta = math.radians(5)
    omega = 0.0

    results = []

    time = 0.0

    while  time <= T:
        if control:

    # PD cotrol
           u = -kp * theta - kd * omega
        else:
            u =0.0

 # save result
        theta_deg = math.degrees(theta)  # real number 

        results.append([time,theta,theta_deg,omega, u])

 #equation 
        alpha = (g/L) * math.sin(theta) + u
  #Euler method
        omega = omega + alpha * dt
        theta = theta + omega * dt

        time = time + dt
    return results

 # run simulation
free_results = simulate(control = False)
control_results = simulate(control = True)


 # save csv
with open("free_result.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["time", "theta_rad", "theta_deg", "omega", "u"])
    writer.writerows(free_results)

with open("control_result.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["time", "theta_rad", "theta_deg", "omega", "u"])
    writer.writerows(control_results)




times = [row[0] for row in free_results]
free_angles = [row[2] for row in free_results]
control_angles = [row[2] for row in control_results]



plt.plot(times, free_angles, label="No control")
plt.plot(times, control_angles, label="PD control")
plt.xlabel("Time [s]")
plt.ylabel("Angle theta [deg]")
plt.title("Inverted Pendulum: No Control vs PD Control")
plt.grid(True)
plt.legend()
plt.savefig("comparison_graph.png")
plt.close()



#animation        #L=1.0

fig, axes = plt.subplots(1,2, figsize=(10,5)) 

ax1 = axes[0]
ax2 = axes[1]

ax1.set_title("No control")
ax2.set_title("PD control")

for ax in axes:
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-0.2, 1.2)
    ax.set_aspect("equal")
    ax.grid(True)
    ax.plot(0,0, "ko")

free_line, = ax1.plot([], [], "o-", linewidth =4, color="red" )
control_line, = ax2.plot([], [], "o-", linewidth=4, color="blue")

time_text = fig.text(0.45,0.93,"",fontsize=14)



def update(frame):

    # No control
    theta_free = free_results[frame][1]

    x_free =  L * math.sin(theta_free)
    y_free =  L * math.cos(theta_free)

#PD control
    theta_control = control_results[frame][1]

    x_control = L * math.sin(theta_control)
    y_control = L * math.cos(theta_control)



    free_line.set_data([0, x_free], [0, y_free])
    control_line.set_data([0,x_control],[0,y_control])

    time_text.set_text(f"time = {free_results[frame][0]:.2f} s")

    return line,

ani = animation.FuncAnimation(
    fig,
    update,
    frames=len(free_results),
    interval=20,
    blit=False
)

plt.tight_layout()
plt.show()

print("Simulation finished.")
print("free_result.csv saved.")
print("control_result.csv saved.")
print("comparison_graph.png saved.")
print(f"Final angle without control: {free_angles[-1]:.2f} deg")
print(f"Final angle with control: {control_angles[-1]:.2f} deg")


