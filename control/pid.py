class PIDController:
    def __init__(self, kp: float, ki: float, kd: float, dt: float = 0.01):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.dt = dt
        self.integral = 0.0
        self.prev_error = 0.0

    def compute_pi(self, setpoint: float, measurement: float) -> float:
        error = setpoint - measurement
        self.integral += error * self.dt
        return (self.kp * error) + (self.ki * self.integral)
