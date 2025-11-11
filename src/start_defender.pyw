import os, subprocess, webbrowser, time, sys

# Base directory (root of project)
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
main_py = os.path.join(base, "src", "main.py")

# Start the main defender system
subprocess.Popen([sys.executable, main_py], cwd=base)

# Wait a few seconds for Flask to start
time.sleep(3)

# Open the dashboard in the user's default browser
webbrowser.open("http://127.0.0.1:5000")

# Keep the process running until closed
while True:
    time.sleep(10)
