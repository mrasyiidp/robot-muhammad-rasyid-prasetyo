from control.pid import PIDController


def test_anti_windup_clamps_integral():
    pid = PIDController(kp=1.0, ki=2.0, kd=0.0, dt=1.0, integral_limit=5.0)
    output = 0.0
    for _ in range(20):
        output = pid.compute(setpoint=100.0, measurement=0.0)
    assert pid.integral == 5.0
    assert output == 110.0
