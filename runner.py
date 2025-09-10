import tkinter as tk
import subprocess

def launch_ros():
    # Command to run roslaunch in a new terminal
    cmd = ['gnome-terminal', '--', 'roslaunch', 'my_pkg', 'my_launch.launch']
    subprocess.Popen(cmd)

root = tk.Tk()
root.title("ROS Launcher")

btn = tk.Button(root, text="Launch ROS Nodes", command=launch_ros)
btn.pack(padx=20, pady=20)

root.mainloop()

