from pid import PID

def test_output_tersaturasi():
    pid = PID(kp=10, ki=0, kd=0, out_min=-1, out_max=1)
    assert pid.update(setpoint=100, measurement=0, dt=0.1) == 1

def test_error_nol_keluaran_nol():
    pid = PID(kp=1, ki=0, kd=0)
    assert pid.update(setpoint=5, measurement=5, dt=0.1) == 0

def test_anti_windup_integral_dibatasi():
    pid = PID(kp=0, ki=1, kd=0, out_min=-1, out_max=1)
    for _ in range(1000):
        pid.update(setpoint=100, measurement=0, dt=0.1)
    assert pid.integral <= 1