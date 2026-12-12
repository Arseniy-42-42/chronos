
"""Графическое приложение Chronos: таймер и секундомер."""

import tkinter as tk
from tkinter import ttk, messagebox
import time


class ChronosApp:
    """Приложение для работы с таймером и секундомером."""

    def __init__(self, root):
        """Инициализация окна и компонентов приложения."""
        self.root = root
        self.root.title("Chronos — Таймер и секундомер")
        self.root.geometry("650x550")
        self.root.minsize(520, 480)
        self.root.configure(bg="#F4F6F9")

        # Переменные секундомера
        self.stopwatch_running = False
        self.stopwatch_start_time = 0
        self.stopwatch_elapsed = 0
        self.stopwatch_after_id = None

        # Переменные таймера
        self.timer_running = False
        self.timer_remaining = None
        self.timer_deadline = 0
        self.timer_after_id = None

        self.create_styles()
        self.create_menu()
        self.create_interface()

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    def create_styles(self):
        """Настройка стилей элементов интерфейса."""

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TNotebook",
            background="#F4F6F9",
            borderwidth=0
        )

        style.configure(
            "TNotebook.Tab",
            padding=(18, 10),
            font=("Arial", 10, "bold")
        )

        style.map(
            "TNotebook.Tab",
            background=[
                ("selected", "#FFFFFF"),
                ("!selected", "#E5E9F0")
            ]
        )

        style.configure(
            "TFrame",
            background="#FFFFFF"
        )

        style.configure(
            "TLabel",
            background="#FFFFFF",
            foreground="#263445"
        )

    def create_menu(self):
        """Создание главного меню приложения."""

        menu_bar = tk.Menu(self.root)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(
            label="Выход",
            command=self.close_app
        )

        view_menu = tk.Menu(menu_bar, tearoff=0)
        view_menu.add_command(
            label="Стандартный размер",
            command=lambda: self.root.geometry("650x550")
        )
        view_menu.add_command(
            label="Большой размер",
            command=lambda: self.root.geometry("850x650")
        )

        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(
            label="О программе",
            command=self.show_about
        )

        menu_bar.add_cascade(
            label="Файл",
            menu=file_menu
        )
        menu_bar.add_cascade(
            label="Вид",
            menu=view_menu
        )
        menu_bar.add_cascade(
            label="Справка",
            menu=help_menu
        )

        self.root.config(menu=menu_bar)

    def create_interface(self):
        """Создание главного интерфейса."""

        title = tk.Label(
            self.root,
            text="CHRONOS",
            font=("Arial", 27, "bold"),
            bg="#F4F6F9",
            fg="#263445"
        )
        title.pack(pady=(15, 2))

        subtitle = tk.Label(
            self.root,
            text="ТАЙМЕР И СЕКУНДОМЕР",
            font=("Arial", 10),
            bg="#F4F6F9",
            fg="#778394"
        )
        subtitle.pack(pady=(0, 12))

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 15)
        )

        self.create_stopwatch_tab()
        self.create_timer_tab()

    def create_button(
        self, parent, text, command, color, hover_color
    ):
        """Создание стилизованной кнопки."""

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 10, "bold"),
            bg=color,
            fg="white",
            activebackground=hover_color,
            activeforeground="white",
            width=11,
            height=2,
            relief="flat",
            bd=0,
            cursor="hand2"
        )

        return button

    def format_time(self, elapsed):
        """Преобразование секунд в формат ЧЧ:ММ:СС.сотые."""

        hours = int(elapsed // 3600)
        minutes = int((elapsed % 3600) // 60)
        seconds = int(elapsed % 60)
        centiseconds = int((elapsed % 1) * 100)

        return (
            f"{hours:02d}:"
            f"{minutes:02d}:"
            f"{seconds:02d}."
            f"{centiseconds:02d}"
        )

    def create_stopwatch_tab(self):
        """Создание вкладки секундомера."""

        frame = ttk.Frame(self.tabs)
        self.tabs.add(frame, text="Секундомер")

        tk.Label(
            frame,
            text="СЕКУНДОМЕР",
            font=("Arial", 15, "bold"),
            bg="#FFFFFF",
            fg="#263445"
        ).pack(pady=(25, 5))

        self.stopwatch_display = tk.Label(
            frame,
            text="00:00:00.00",
            font=("Arial", 36, "bold"),
            bg="#FFFFFF",
            fg="#263445"
        )
        self.stopwatch_display.pack(pady=25)

        buttons = tk.Frame(
            frame,
            bg="#FFFFFF"
        )
        buttons.pack(pady=10)

        self.create_button(
            buttons,
            "▶ Старт",
            self.start_stopwatch,
            "#2E9D68",
            "#247D53"
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "⏸ Пауза",
            self.pause_stopwatch,
            "#E5A32B",
            "#C58A1D"
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "↻ Сброс",
            self.reset_stopwatch,
            "#D9534F",
            "#B83E3A"
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "⚑ Круг",
            self.record_lap,
            "#477FC1",
            "#35659D"
        ).pack(side="left", padx=5)

        tk.Label(
            frame,
            text="ПРОМЕЖУТОЧНЫЕ РЕЗУЛЬТАТЫ",
            font=("Arial", 9, "bold"),
            bg="#FFFFFF",
            fg="#778394"
        ).pack(pady=(20, 5))

        list_frame = tk.Frame(
            frame,
            bg="#FFFFFF"
        )
        list_frame.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0, 15)
        )

        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        self.lap_list = tk.Listbox(
            list_frame,
            height=5,
            font=("Arial", 10),
            bg="#F4F6F9",
            fg="#263445",
            relief="flat",
            yscrollcommand=scrollbar.set
        )
        self.lap_list.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.config(command=self.lap_list.yview)

    def start_stopwatch(self):
        """Запуск или продолжение секундомера."""

        if not self.stopwatch_running:
            # Монотонный счётчик обеспечивает точное измерение интервала.
            self.stopwatch_start_time = time.perf_counter()
            self.stopwatch_running = True
            self.update_stopwatch()

    def pause_stopwatch(self):
        """Приостановка секундомера."""

        if self.stopwatch_running:
            self.stopwatch_elapsed += (
                time.perf_counter() - self.stopwatch_start_time
            )

            self.stopwatch_running = False

            if self.stopwatch_after_id is not None:
                self.root.after_cancel(
                    self.stopwatch_after_id
                )
                self.stopwatch_after_id = None

            self.stopwatch_display.config(
                text=self.format_time(self.stopwatch_elapsed)
            )

    def reset_stopwatch(self):
        """Сброс секундомера."""

        self.pause_stopwatch()

        self.stopwatch_elapsed = 0
        self.stopwatch_start_time = 0

        self.stopwatch_display.config(
            text="00:00:00.00"
        )

        self.lap_list.delete(0, tk.END)

    def update_stopwatch(self):
        """Обновление показаний секундомера."""

        if not self.stopwatch_running:
            return

        # Учитываем время текущего запуска и ранее сохранённое время.
        elapsed = (
            self.stopwatch_elapsed
            + time.perf_counter()
            - self.stopwatch_start_time
        )

        self.stopwatch_display.config(
            text=self.format_time(elapsed)
        )

        self.stopwatch_after_id = self.root.after(
            10,
            self.update_stopwatch
        )

    def record_lap(self):
        """Запись промежуточного результата."""

        if not self.stopwatch_running:
            return

        # Учитываем время текущего запуска и ранее сохранённое время.
        elapsed = (
            self.stopwatch_elapsed
            + time.perf_counter()
            - self.stopwatch_start_time
        )

        lap_number = self.lap_list.size() + 1

        self.lap_list.insert(
            tk.END,
            f"Круг {lap_number}: {self.format_time(elapsed)}"
        )

    def create_timer_tab(self):
        """Создание вкладки таймера."""

        frame = ttk.Frame(self.tabs)
        self.tabs.add(frame, text="Таймер")

        tk.Label(
            frame,
            text="ОБРАТНЫЙ ОТСЧЁТ",
            font=("Arial", 15, "bold"),
            bg="#FFFFFF",
            fg="#263445"
        ).pack(pady=(25, 15))

        tk.Label(
            frame,
            text="Установите время",
            font=("Arial", 12),
            bg="#FFFFFF",
            fg="#778394"
        ).pack(pady=5)

        inputs = tk.Frame(
            frame,
            bg="#FFFFFF"
        )
        inputs.pack(pady=10)

        self.hours = tk.StringVar(value="00")
        self.minutes = tk.StringVar(value="05")
        self.seconds = tk.StringVar(value="00")

        for variable, label in [
            (self.hours, "Часы"),
            (self.minutes, "Минуты"),
            (self.seconds, "Секунды")
        ]:
            group = tk.Frame(
                inputs,
                bg="#FFFFFF"
            )
            group.pack(side="left", padx=12)

            tk.Entry(
                group,
                textvariable=variable,
                width=6,
                justify="center",
                font=("Arial", 17),
                relief="solid",
                bd=1
            ).pack()

            tk.Label(
                group,
                text=label,
                font=("Arial", 10),
                bg="#FFFFFF",
                fg="#778394"
            ).pack(pady=5)

        self.timer_display = tk.Label(
            frame,
            text="00:05:00",
            font=("Arial", 36, "bold"),
            bg="#FFFFFF",
            fg="#263445"
        )
        self.timer_display.pack(pady=20)

        buttons = tk.Frame(
            frame,
            bg="#FFFFFF"
        )
        buttons.pack(pady=15)

        self.create_button(
            buttons,
            "▶ Старт",
            self.start_timer,
            "#2E9D68",
            "#247D53"
        ).pack(side="left", padx=6)

        self.create_button(
            buttons,
            "⏸ Пауза",
            self.pause_timer,
            "#E5A32B",
            "#C58A1D"
        ).pack(side="left", padx=6)

        self.create_button(
            buttons,
            "↻ Сброс",
            self.reset_timer,
            "#D9534F",
            "#B83E3A"
        ).pack(side="left", padx=6)

        tk.Label(
            frame,
            text="CHRONOS  |  Время под контролем",
            font=("Arial", 9),
            bg="#FFFFFF",
            fg="#A0A8B3"
        ).pack(side="bottom", pady=12)

    def get_timer_input(self):
        """Получение и проверка введённого времени."""

        try:
            hours = int(self.hours.get())
            minutes = int(self.minutes.get())
            seconds = int(self.seconds.get())

            # Проверяем допустимые диапазоны часов, минут и секунд.
            if (
                hours < 0
                or minutes < 0 or minutes > 59
                or seconds < 0 or seconds > 59
            ):
                raise ValueError

            total_seconds = (
                hours * 3600
                + minutes * 60
                + seconds
            )

            if total_seconds <= 0:
                raise ValueError

            return total_seconds

        except ValueError:
            messagebox.showerror(
                "Ошибка ввода",
                "Введите корректное время.\n"
                "Часы должны быть неотрицательными.\n"
                "Минуты и секунды должны быть от 0 до 59.\n"
                "Общее время должно быть больше нуля."
            )
            return None

    def start_timer(self):
        """Запуск или продолжение таймера."""

        if self.timer_running:
            return

        if (
            self.timer_remaining is None
            or self.timer_remaining <= 0
        ):
            self.timer_remaining = self.get_timer_input()

            if self.timer_remaining is None:
                return

        # Фиксируем момент окончания, не накапливая задержки обновления.
        self.timer_deadline = (
            time.perf_counter() + self.timer_remaining
        )

        self.timer_running = True
        self.update_timer()

    def pause_timer(self):
        """Приостановка таймера."""

        if self.timer_running:
            self.timer_remaining = max(
                0,
                self.timer_deadline - time.perf_counter()
            )

            self.timer_running = False

            if self.timer_after_id is not None:
                self.root.after_cancel(
                    self.timer_after_id
                )
                self.timer_after_id = None

            # Округляем вверх, чтобы остаток секунды не отображался как ноль.
            total = int(self.timer_remaining + 0.999)
            self.timer_display.config(
                text=f"{total // 3600:02d}:"
                f"{(total % 3600) // 60:02d}:"
                f"{total % 60:02d}"
            )

    def reset_timer(self):
        """Сброс таймера."""

        self.pause_timer()
        self.timer_remaining = None

        try:
            hours = int(self.hours.get())
            minutes = int(self.minutes.get())
            seconds = int(self.seconds.get())

            # Проверяем допустимые диапазоны часов, минут и секунд.
            if (
                hours < 0
                or minutes < 0 or minutes > 59
                or seconds < 0 or seconds > 59
            ):
                raise ValueError

            self.timer_display.config(
                text=f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            )

        except ValueError:
            self.timer_display.config(
                text="00:00:00"
            )

    def update_timer(self):
        """Обновление обратного отсчёта."""

        if not self.timer_running:
            return

        self.timer_remaining = max(
            0,
            self.timer_deadline - time.perf_counter()
        )

        # Округляем вверх для корректного отображения оставшихся секунд.
        total = int(self.timer_remaining + 0.999)

        hours = total // 3600
        minutes = (total % 3600) // 60
        seconds = total % 60

        self.timer_display.config(
            text=f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        )

        if self.timer_remaining <= 0:
            self.timer_running = False
            self.timer_remaining = 0
            self.timer_after_id = None

            messagebox.showinfo(
                "Chronos",
                "Время вышло!"
            )
            return

        self.timer_after_id = self.root.after(
            100,
            self.update_timer
        )

    def show_about(self):
        """Отображение информации о программе."""

        messagebox.showinfo(
            "О программе",
            "Chronos — приложение для работы "
            "с таймером и секундомером.\n\n"
            "Версия 1.0\n"
            "Разработано на Python с использованием Tkinter."
        )

    def close_app(self):
        """Корректное закрытие приложения."""

        if self.stopwatch_after_id is not None:
            self.root.after_cancel(self.stopwatch_after_id)

        if self.timer_after_id is not None:
            self.root.after_cancel(self.timer_after_id)

        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = ChronosApp(root)
    root.mainloop()
