import numpy as np
from fusion.state import RobotState


class ExtendedKalmanFilter:
    def __init__(self, process_noise: float = 0.01):
        self.state = RobotState()
        self.Q = np.eye(6) * process_noise
        self.R_gps = np.diag([1.0, 1.0, 0.1])
        self.R_imu = np.diag([0.05, 0.05, 0.02, 0.01, 0.01, 0.01])

    def predict(self, dt: float, u: np.ndarray) -> None:
        x, y, theta = self.state.x[:3]
        vx, vy, omega = u
        self.state.x[0] = x + vx * dt * np.cos(theta)
        self.state.x[1] = y + vx * dt * np.sin(theta)
        self.state.x[2] = theta + omega * dt
        self.state.x[3:] = u
        F = np.eye(6)
        F[0, 2] = -vx * dt * np.sin(theta)
        F[1, 2] = vx * dt * np.cos(theta)
        self.state.P = F @ self.state.P @ F.T + self.Q

    def update_gps(self, measurement: np.ndarray) -> None:
        H = np.zeros((3, 6))
        H[0, 0] = H[1, 1] = H[2, 2] = 1.0
        self._update(measurement, H, self.R_gps)

    def update_imu(self, measurement: np.ndarray) -> None:
        H = np.zeros((6, 6))
        for i in range(6):
            H[i, i] = 1.0
        self._update(measurement, H, self.R_imu)

    def _update(self, z: np.ndarray, H: np.ndarray, R: np.ndarray) -> None:
        y = z - H @ self.state.x
        S = H @ self.state.P @ H.T + R
        K = self.state.P @ H.T @ np.linalg.inv(S)
        self.state.x = self.state.x + K @ y
        self.state.P = (np.eye(6) - K @ H) @ self.state.P
