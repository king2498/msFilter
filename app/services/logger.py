import time

def log_step(step, detail=""):
    print(f"[{time.strftime('%H:%M:%S')}] {step}: {detail}")