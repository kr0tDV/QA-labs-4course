from __future__ import annotations
from typing import List, Tuple


class FileManager:
    HEADER = ("t", "N")

    @staticmethod
    def save_csv(path: str, times: List[float], values: List[float]) -> None:
        if len(times) != len(values):
            raise ValueError("Размеры массивов времени и значений должны совпадать")
        with open(path, "w", newline="", encoding="utf-8") as f:
            f.write(",".join(FileManager.HEADER) + "\n")
            for t, v in zip(times, values):
                f.write(f"{t},{v}\n")

    @staticmethod
    def load_csv(path: str) -> Tuple[List[float], List[float]]:
        times, values = [], []
        with open(path, "r", encoding="utf-8") as f:
            lines = [ln.strip() for ln in f if ln.strip()]
        if not lines:
            raise ValueError("Файл пуст")
        header = tuple(lines[0].split(","))
        if header != FileManager.HEADER:
            raise ValueError("Неверный формат файла (ожидается заголовок t,N)")
        for line in lines[1:]:
            parts = line.split(",")
            if len(parts) != 2:
                raise ValueError(f"Ожидалось 2 колонки, получено {len(parts)}")
            times.append(float(parts[0]))
            values.append(float(parts[1]))
        return times, values