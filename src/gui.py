import tkinter as tk
from tkinter import scrolledtext
import threading, time, os, sys
from src import monitor, detector, healer

class DefenderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🛡️ Self-Healing Defender")
        self.root.geometry("700x450")
        self.root.configure(bg="#111")

        tk.Label(root, text="Self-Healing Defender", fg="lime", bg="#111", font=("Consolas", 18)).pack(pady=10)

        self.log_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, bg="#000", fg="lime", font=("Consolas", 10))
        self.log_box.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.log_box.insert(tk.END, "[INFO] System ready.\n")

        button_frame = tk.Frame(root, bg="#111")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Start Defender", command=self.start_defender, bg="#0f0", fg="black",
                  font=("Consolas", 12)).grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="Exit", command=root.destroy, bg="#f00", fg="white",
                  font=("Consolas", 12)).grid(row=0, column=1, padx=10)

    def start_defender(self):
        self.log("[INFO] Launching background tasks...")
        threading.Thread(target=self.run_defender, daemon=True).start()

    def run_defender(self):
        try:
            self.log("[+] Starting monitor...")
            monitor.run_capture()
            self.log("[+] Running detector...")
            detector.run_detection()
            self.log("[+] Activating healer...")
            healer.auto_heal()
            self.log("[SUCCESS] All modules active.")
        except Exception as e:
            self.log(f"[ERROR] {str(e)}")

    def log(self, msg):
        self.log_box.insert(tk.END, f"{msg}\n")
        self.log_box.see(tk.END)

def main():
    root = tk.Tk()
    DefenderApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
