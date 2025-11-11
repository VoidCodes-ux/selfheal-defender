"""
VoidCodes Self-Healing Network Defender
Cyber Eye GUI Edition 🧠👁️
----------------------------------------------------
All graphics are dynamically generated (no images).
"""

import os
import threading
import tkinter as tk
from tkinter import ttk, scrolledtext
from src.main import DefenderCore
import math, random


class DefenderGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 VoidCodes Self-Healing Network Defender")
        self.root.geometry("900x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#0a0a0a")

        # Core defender
        self.defender = DefenderCore()
        self.running = False

        # 🎨 BACKGROUND CANVAS — DYNAMIC CYBER EYES
        self.canvas = tk.Canvas(self.root, bg="#0a0a0a", highlightthickness=0)
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.draw_eyes()

        # Add an overlay frame for widgets (so eyes stay behind)
        self.overlay = tk.Frame(self.root, bg="#0a0a0a")
        self.overlay.place(relwidth=1, relheight=1)

        # ================================
        #  THEME + STYLING
        # ================================
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton",
                        background="#111",
                        foreground="#00ffcc",
                        borderwidth=1,
                        focusthickness=3,
                        font=("Consolas", 12))
        style.configure("TLabel",
                        background="#0a0a0a",
                        foreground="#00ffcc",
                        font=("Consolas", 12))
        style.configure("TFrame", background="#0a0a0a")

        # ================================
        #  HEADER
        # ================================
        header = tk.Label(self.overlay,
                          text="VOIDCODES DEFENDER 👁️",
                          fg="#00ffcc",
                          bg="#0a0a0a",
                          font=("Consolas", 22, "bold"))
        header.pack(pady=10)

        # ================================
        #  CONTROL BUTTONS
        # ================================
        button_frame = ttk.Frame(self.overlay)
        button_frame.pack(pady=15)

        self.start_btn = ttk.Button(button_frame,
                                    text="▶ START DEFENDER",
                                    command=self.start_defender)
        self.start_btn.grid(row=0, column=0, padx=10)

        self.stop_btn = ttk.Button(button_frame,
                                   text="■ STOP DEFENDER",
                                   command=self.stop_defender,
                                   state="disabled")
        self.stop_btn.grid(row=0, column=1, padx=10)

        # ================================
        #  STATUS
        # ================================
        self.status_label = ttk.Label(self.overlay,
                                      text="System Idle",
                                      foreground="#ff3333",
                                      font=("Consolas", 12, "bold"))
        self.status_label.pack(pady=10)

        # ================================
        #  LOG WINDOW
        # ================================
        self.log_window = scrolledtext.ScrolledText(self.overlay,
                                                    wrap=tk.WORD,
                                                    width=100,
                                                    height=20,
                                                    bg="#111",
                                                    fg="#00ffcc",
                                                    font=("Consolas", 10))
        self.log_window.pack(pady=10)
        self.append_log("GUI initialized. Eyes are watching 👁️\n")

        # Start subtle eye animation
        self.animate_eyes()

    # ================================
    #  CYBER EYES BACKGROUND
    # ================================
    def draw_eyes(self):
        w, h = 900, 600
        cx1, cy1 = w * 0.35, h * 0.4
        cx2, cy2 = w * 0.65, h * 0.4
        r_outer = 80
        r_inner = 20

        # Left eye
        self.left_outer = self.canvas.create_oval(cx1 - r_outer, cy1 - r_outer,
                                                  cx1 + r_outer, cy1 + r_outer,
                                                  outline="#00ffcc", width=2)
        self.left_inner = self.canvas.create_oval(cx1 - r_inner, cy1 - r_inner,
                                                  cx1 + r_inner, cy1 + r_inner,
                                                  fill="#00ffcc", outline="")
        # Right eye
        self.right_outer = self.canvas.create_oval(cx2 - r_outer, cy2 - r_outer,
                                                   cx2 + r_outer, cy2 + r_outer,
                                                   outline="#00ffcc", width=2)
        self.right_inner = self.canvas.create_oval(cx2 - r_inner, cy2 - r_inner,
                                                   cx2 + r_inner, cy2 + r_inner,
                                                   fill="#00ffcc", outline="")

        # Veins/glow lines
        for i in range(10):
            x1, y1 = random.randint(100, 800), random.randint(400, 580)
            x2, y2 = x1 + random.randint(-40, 40), y1 + random.randint(-40, 40)
            self.canvas.create_line(x1, y1, x2, y2, fill="#004444", width=1)

    def animate_eyes(self):
        """Animate eyes — subtle pulsing effect."""
        t = (math.sin(self.root.winfo_pointerx() / 100) + 1) / 2
        glow = int(50 + t * 205)
        color = f"#{glow:02x}ffcc"
        self.canvas.itemconfig(self.left_inner, fill=color)
        self.canvas.itemconfig(self.right_inner, fill=color)
        self.root.after(120, self.animate_eyes)

    # ================================
    #  LOG + CONTROL
    # ================================
    def append_log(self, message):
        self.log_window.insert(tk.END, message + "\n")
        self.log_window.see(tk.END)

    def start_defender(self):
        if not self.running:
            self.running = True
            self.start_btn.config(state="disabled")
            self.stop_btn.config(state="normal")
            self.status_label.config(text="🟢 System Active", foreground="#00ffcc")
            self.append_log("[INFO] Launching background tasks...")

            thread = threading.Thread(target=self._start_defender_bg, daemon=True)
            thread.start()

    def _start_defender_bg(self):
        try:
            self.defender.start_system()
            self.append_log("[SUCCESS] All modules active.")
        except Exception as e:
            self.append_log(f"[ERROR] Startup failed: {e}")

    def stop_defender(self):
        if self.running:
            self.running = False
            self.status_label.config(text="🔴 System Stopped", foreground="#ff3333")
            self.append_log("[INFO] Shutting down system...")
            self.defender.stop_system()
            self.start_btn.config(state="normal")
            self.stop_btn.config(state="disabled")


# ================================
#  MAIN ENTRY
# ================================
if __name__ == "__main__":
    root = tk.Tk()
    app = DefenderGUI(root)
    root.mainloop()
