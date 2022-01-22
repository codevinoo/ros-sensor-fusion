import numpy as np
from fusion.ekf import ExtendedKalmanFilter


def run_simulation(steps: int = 100, noise: float = 0.1) -> list[tuple[float, float]]:
    ekf = ExtendedKalmanFilter(process_noise=noise)
    trajectory = []
    for t in range(steps):
        dt = 0.1
        u = np.array([0.5, 0.0, 0.05])
        ekf.predict(dt, u)
        gps_meas = ekf.state.x[:3] + np.random.randn(3) * 0.5
        ekf.update_gps(gps_meas)
        trajectory.append(ekf.state.pose[:2])
    return trajectory
