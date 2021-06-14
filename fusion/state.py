import numpy as np


class RobotState:
    """State vector: [x, y, theta, vx, vy, omega]"""

    def __init__(self, x=0.0, y=0.0, theta=0.0):
        self.x = np.array([x, y, theta, 0.0, 0.0, 0.0], dtype=float)
        self.P = np.eye(6) * 0.1

    @property
    def pose(self) -> tuple[float, float, float]:
        return float(self.x[0]), float(self.x[1]), float(self.x[2])
