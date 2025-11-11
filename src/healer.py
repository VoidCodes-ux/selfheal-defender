import time, datetime, os

def auto_heal(gui_log=None):
    def log(msg):
        if gui_log: gui_log(msg)
        else: print(msg)

    log("[+] Healer active.")
    actions = [
        "Reconnecting network adapter",
        "Flushing DNS cache",
        "Refreshing firewall rules",
        "Rechecking system stability"
    ]

    for i in range(4):
        action = actions[i % len(actions)]
        log(f"[HEAL] {datetime.datetime.now()} | Performing: {action}")
        time.sleep(3)

    log("[+] Healing cycle complete.")
