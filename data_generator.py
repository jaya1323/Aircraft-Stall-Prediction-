import numpy as np
import pandas as pd

def generate_flight_data(n_samples=1000):
    np.random.seed(42)

    speed = np.random.uniform(40, 200, n_samples)
    angle_of_attack = np.random.uniform(0, 20, n_samples)

    stall = ((angle_of_attack > 15) & (speed < 80)).astype(int)

    df = pd.DataFrame({
        'speed': speed,
        'angle_of_attack': angle_of_attack,
        'stall': stall
    })

    return df
