import sys
import os

# Добавляем папку с приложением в пути поиска модулей
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'population_app')))