import numpy as np
from fusion.ekf import ExtendedKalmanFilter


def test_predict_updates_pose():
    ekf = ExtendedKalmanFilter()
    ekf.predict(0.1, np.array([1.0, 0.0, 0.0]))
    x, y, _ = ekf.state.pose
    assert x > 0
