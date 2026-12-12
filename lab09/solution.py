import numpy as np

def make_hours():
    return np.arange(0, 22, 3).tolist()

def vector_report(values):
    arr = np.array(values, dtype=float)
    return {
        'third': arr[2],
        'last':  arr[-1],
        'mid_slice': arr[2:6].tolist(),
        'every_second': arr[::2].tolist(),
        'reversed': arr[::-1].tolist()
    }

def change_vector(values):
    arr = np.array(values).copy()
    arr[2:5] = 99.0
    arr[::2] = -1.0
    return arr.tolist()

def cap_above(values, limit):
    arr = np.array(values).copy()
    mask = arr > limit
    arr[mask] = limit
    return arr.tolist()

def celsius_to_fahrenheit(values):
    return [c * 9.0 / 5.0 + 32.0 for c in values].tolist()
