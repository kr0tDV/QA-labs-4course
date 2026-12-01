from __future__ import annotations
from dataclasses import dataclass
from typing import List


class ValidationError(ValueError):

    pass

@dataclass
class PopulationParams:
    N0: float          # начальная численность
    r: float           # скорость роста (может быть < 0 — спад)
    K: float           # ёмкость среды
    dt: float          # шаг моделирования
    model: str = "logistic" 

    def validate(self) -> None:
        if self.N0 < 0:
            raise ValidationError("Начальная численность N0 не может быть отрицательной")
        if self.K <= 0:
            raise ValidationError("Ёмкость среды K должна быть больше нуля")
        if self.dt <= 0:
            raise ValidationError("Шаг моделирования dt должен быть больше нуля")
        if self.model not in ("exponential", "logistic"):
            raise ValidationError(f"Неизвестная модель: {self.model}")


class PopulationModel:

    def __init__(self, N0: float, r: float, K: float, dt: float, model: str = "logistic"):
        self.params = PopulationParams(N0=N0, r=r, K=K, dt=dt, model=model)
        self.params.validate()

    def step(self, N: float) -> float:
        p = self.params
        if p.model == "exponential":
            return N * (1 + p.r * p.dt)
        return N + p.r * N * (1 - N / p.K) * p.dt

    def calculate(self, steps: int) -> List[float]:
        if steps < 1:
            raise ValidationError("Количество шагов должно быть >= 1")
        result = [self.params.N0]
        for _ in range(steps):
            result.append(self.step(result[-1]))
        return result

    def time_axis(self, steps: int) -> List[float]:
        return [i * self.params.dt for i in range(steps + 1)]