import sys
import os
import time

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'population_app')))

from population_model import PopulationModel

def run_benchmark():
    print("=== ТЕСТИРОВАНИЕ ПРОИЗВОДИТЕЛЬНОСТИ ===")
    print(f"{'Шагов (T)':<15} | {'Время (сек)':<15} | {'Статус'}")
    print("-" * 45)

    steps_to_test = [1000, 10000, 100000, 1000000]

    for steps in steps_to_test:
        # Инициализируем модель с стандартными параметрами
        model = PopulationModel(N0=10, r=0.1, K=1000, dt=1)
        
        start_time = time.perf_counter()
        
        try:
            # Выполняем расчет
            result = model.calculate(steps)
            end_time = time.perf_counter()
            elapsed = end_time - start_time
            
            status = "OK" if elapsed < 2.0 else "SLOW (медленно)"
            print(f"{steps:<15} | {elapsed:<15.4f} | {status}")
            
        except Exception as e:
            print(f"{steps:<15} | {'ERROR':<15} | {e}")

    print("========================================")

if __name__ == "__main__":
    run_benchmark()