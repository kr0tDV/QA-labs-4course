from typing import List


class PlotBuilder:
    @staticmethod
    def build(ax, times: List[float], values: List[float],
              title: str = "Динамика популяции") -> None:
        ax.clear()
        ax.plot(times, values, marker="o", markersize=3)
        ax.set_xlabel("Время t")
        ax.set_ylabel("Численность N")
        ax.set_title(title)
        ax.grid(True)