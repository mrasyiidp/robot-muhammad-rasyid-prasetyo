class PIDController:
    def __init__(
        self,
        kp: float,
        ki: float,
        kd: float,
        dt: float = 0.01,
        integral_limit: float = 100.0,
    ):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.dt = dt
        self.integral_limit = abs(integral_limit)
        self.integral = 0.0
        self.prev_error = 0.0

    def _clamp(self, value: float, limit: float) -> float:
        return max(-limit, min(limit, value))

    def reset(self) -> None:
        self.integral = 0.0
        self.prev_error = 0.0

    def compute(self, setpoint: float, measurement: float) -> float:
        error = setpoint - measurement
        self.integral = self._clamp(self.integral + error * self.dt, self.integral_limit)
        derivative = (error - self.prev_error) / self.dt
        self.prev_error = error
        return (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)
