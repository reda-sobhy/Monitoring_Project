import multiprocessing
import threading
import time
import psutil
import os
import math
import random

def stress_test(duration, target_utilization=0.98):
    """
    Run a CPU stress test for a specified duration,
    aiming for about 98% utilization.
    """
    num_cores = psutil.cpu_count(logical=True)
    end_time = time.time() + duration

    def load_core(core_id):
        # Optionally bind this process to a specific core (Linux only)
        try:
            os.sched_setaffinity(0, {core_id})
        except Exception:
            pass

        busy_time = target_utilization  # fraction of each second to stay busy
        idle_time = 1.0 - busy_time

        while time.time() < end_time:
            start = time.time()
            # Busy loop for busy_time seconds
            while (time.time() - start) < busy_time:
                x = random.random()
                _ = math.sqrt(x) ** 5 + math.sin(x * 10)
            # Idle for remaining fraction to control CPU usage
            if idle_time > 0:
                time.sleep(idle_time)

    # Spawn one process per logical core
    processes = []
    for i in range(num_cores):
        p = multiprocessing.Process(target=load_core, args=(i,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()


def run_stress_test_async(duration, target_utilization=0.98, callback=None):
    """
    Run stress test asynchronously in a separate thread.
    """
    def run_test():
        stress_test(duration, target_utilization)
        if callback:
            callback()
    
    thread = threading.Thread(target=run_test, daemon=True)
    thread.start()
    return thread
