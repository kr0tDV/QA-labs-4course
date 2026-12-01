import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from population_model import PopulationModel, ValidationError
from file_manager import FileManager
from plot_builder import PlotBuilder


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Моделирование популяции — вариант 14")
        self.geometry("1100x700")
        self._times: list[float] = []
        self._values: list[float] = []
        self._build_ui()

    def _build_ui(self):
        left = ttk.Frame(self, padding=10)
        left.pack(side=tk.LEFT, fill=tk.Y)

        self.vars = {
            "N0": tk.StringVar(value="10"),
            "r": tk.StringVar(value="0.3"),
            "K": tk.StringVar(value="1000"),
            "dt": tk.StringVar(value="1"),
            "steps": tk.StringVar(value="50"),
        }
        labels = {
            "N0": "Начальная численность N0:",
            "r": "Скорость роста r:",
            "K": "Ёмкость среды K:",
            "dt": "Шаг dt:",
            "steps": "Кол-во шагов:",
        }
        for key in ("N0", "r", "K", "dt", "steps"):
            ttk.Label(left, text=labels[key]).pack(anchor="w", pady=(6, 0))
            ttk.Entry(left, textvariable=self.vars[key], width=20).pack(anchor="w")

        ttk.Label(left, text="Модель:").pack(anchor="w", pady=(6, 0))
        self.model_var = tk.StringVar(value="logistic")
        ttk.Radiobutton(left, text="Логистическая", variable=self.model_var,
                        value="logistic").pack(anchor="w")
        ttk.Radiobutton(left, text="Экспоненциальная", variable=self.model_var,
                        value="exponential").pack(anchor="w")

        ttk.Button(left, text="Рассчитать", command=self.on_calculate).pack(fill=tk.X, pady=(12, 4))
        ttk.Button(left, text="Сохранить CSV", command=self.on_save).pack(fill=tk.X, pady=4)
        ttk.Button(left, text="Загрузить CSV", command=self.on_load).pack(fill=tk.X, pady=4)
        ttk.Button(left, text="Очистить", command=self.on_clear).pack(fill=tk.X, pady=4)

        right = ttk.PanedWindow(self, orient=tk.VERTICAL)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        table_frame = ttk.Frame(right)
        self.tree = ttk.Treeview(table_frame, columns=("t", "N"),
                                 show="headings", height=8)
        self.tree.heading("t", text="t")
        self.tree.heading("N", text="N")
        self.tree.column("t", width=80, anchor="center")
        self.tree.column("N", width=120, anchor="center")
        scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        right.add(table_frame, weight=1)

        plot_frame = ttk.Frame(right)
        self.figure = Figure(figsize=(6, 3), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figure, master=plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        right.add(plot_frame, weight=2)

    def _read_params(self):
        try:
            return (
                float(self.vars["N0"].get()),
                float(self.vars["r"].get()),
                float(self.vars["K"].get()),
                float(self.vars["dt"].get()),
                int(self.vars["steps"].get()),
            )
        except ValueError as e:
            raise ValidationError(f"Некорректное числовое значение: {e}")

    def on_calculate(self):
        try:
            N0, r, K, dt, steps = self._read_params()
            model = PopulationModel(N0, r, K, dt, model=self.model_var.get())
            values = model.calculate(steps)
            times = model.time_axis(steps)
        except ValidationError as e:
            messagebox.showerror("Ошибка валидации", str(e))
            return
        self._times, self._values = times, values
        self._fill_table(times, values)
        PlotBuilder.build(self.ax, times, values)
        self.canvas.draw()

    def _fill_table(self, times, values):
        self.tree.delete(*self.tree.get_children())
        for t, v in zip(times, values):
            self.tree.insert("", tk.END, values=(f"{t:.3f}", f"{v:.3f}"))

    def on_save(self):
        if not self._values:
            messagebox.showinfo("Нет данных", "Сначала выполните расчёт")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv",
                                            filetypes=[("CSV", "*.csv")])
        if not path:
            return
        try:
            FileManager.save_csv(path, self._times, self._values)
            messagebox.showinfo("Готово", f"Сохранено:\n{path}")
        except Exception as e:
            messagebox.showerror("Ошибка сохранения", str(e))

    def on_load(self):
        path = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if not path:
            return
        try:
            times, values = FileManager.load_csv(path)
        except Exception as e:
            messagebox.showerror("Ошибка загрузки", str(e))
            return
        self._times, self._values = times, values
        self._fill_table(times, values)
        PlotBuilder.build(self.ax, times, values)
        self.canvas.draw()

    def on_clear(self):
        self._times, self._values = [], []
        self.tree.delete(*self.tree.get_children())
        self.ax.clear()
        self.canvas.draw()


def run():
    App().mainloop()


if __name__ == "__main__":
    run()