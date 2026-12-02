import pytest
from population_model import PopulationModel, ValidationError


def test_initial_value_is_first():
    m = PopulationModel(N0=10, r=0.5, K=100, dt=1)
    res = m.calculate(5)
    assert len(res) == 6
    assert res[0] == 10


def test_exponential_growth():
    m = PopulationModel(N0=10, r=0.1, K=1000, dt=1, model="exponential")
    res = m.calculate(3)
    assert res[1] == pytest.approx(11.0)
    assert res[2] == pytest.approx(12.1)
    assert res[3] == pytest.approx(13.31)


def test_logistic_stabilizes_at_K():
    m = PopulationModel(N0=10, r=0.5, K=100, dt=1, model="logistic")
    res = m.calculate(200)
    assert res[-1] == pytest.approx(100, abs=1)


def test_zero_initial_stays_zero():
    m = PopulationModel(N0=0, r=0.5, K=100, dt=1)
    assert m.calculate(10) == [0] * 11


def test_zero_growth_rate_is_constant():
    m = PopulationModel(N0=10, r=0, K=100, dt=1)
    assert m.calculate(5) == [10] * 6


def test_negative_N0_raises():
    with pytest.raises(ValidationError):
        PopulationModel(N0=-1, r=0.5, K=100, dt=1)


def test_zero_K_raises():
    with pytest.raises(ValidationError):
        PopulationModel(N0=10, r=0.5, K=0, dt=1)


def test_zero_dt_raises():
    with pytest.raises(ValidationError):
        PopulationModel(N0=10, r=0.5, K=100, dt=0)


def test_unknown_model_raises():
    with pytest.raises(ValidationError):
        PopulationModel(N0=10, r=0.5, K=100, dt=1, model="foo")


def test_steps_zero_raises():
    m = PopulationModel(N0=10, r=0.5, K=100, dt=1)
    with pytest.raises(ValidationError):
        m.calculate(0)


def test_time_axis():
    m = PopulationModel(N0=10, r=0.5, K=100, dt=2)
    assert m.time_axis(3) == [0, 2, 4, 6]