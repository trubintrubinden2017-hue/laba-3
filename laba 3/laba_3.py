import tkinter as tk
from tkinter import messagebox, simpledialog
import random

class GuessNumberGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Угадай число")
        self.root.geometry("450x350")
        self.root.minsize(400, 300)
        
        # Начальные настройки диапазона
        self.min_number = 1
        self.max_number = 100
        
        # Инициализация игры
        self.reset_game()
        
        # Создание меню
        self.create_menu()
        
        # Создание интерфейса
        self.create_widgets()
        
        # Обработка закрытия окна
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Центрирование окна
        self.center_window()
    
    def center_window(self):
        """Центрирование окна на экране"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_menu(self):
        """Создание меню приложения"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Меню "Игра"
        game_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Игра", menu=game_menu)
        game_menu.add_command(label="Новая игра", command=self.reset_game)
        game_menu.add_command(label="Настройки диапазона", command=self.set_range)
        game_menu.add_separator()
        game_menu.add_command(label="Выход", command=self.on_closing)
        
        # Меню "Размер окна"
        size_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Размер окна", menu=size_menu)
        size_menu.add_command(label="Маленький (400x300)", 
                             command=lambda: self.resize_window(400, 300))
        size_menu.add_command(label="Средний (450x350)", 
                             command=lambda: self.resize_window(450, 350))
        size_menu.add_command(label="Большой (500x400)", 
                             command=lambda: self.resize_window(500, 400))
    
    def set_range(self):
        """Настройка диапазона чисел"""
        try:
            # Диалог для минимального числа
            min_val = simpledialog.askinteger(
                "Настройка диапазона", 
                f"Введите минимальное число (текущее: {self.min_number}):",
                parent=self.root,
                minvalue=1,
                maxvalue=999
            )
            
            if min_val is None:  # Пользователь нажал Cancel
                return
                
            # Диалог для максимального числа
            max_val = simpledialog.askinteger(
                "Настройка диапазона", 
                f"Введите максимальное число (текущее: {self.max_number}):",
                parent=self.root,
                minvalue=min_val + 1,
                maxvalue=1000
            )
            
            if max_val is None:  # Пользователь нажал Cancel
                return
            
            # Проверка корректности диапазона
            if max_val <= min_val:
                messagebox.showerror("Ошибка", "Максимальное число должно быть больше минимального!")
                return
            
            # Сохранение новых значений
            self.min_number = min_val
            self.max_number = max_val
            
            # Запуск новой игры с новым диапазоном
            self.reset_game()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при настройке диапазона: {e}")
    
    def resize_window(self, width, height):
        """Изменение размера окна"""
        try:
            self.root.geometry(f"{width}x{height}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось изменить размер окна: {e}")
    
    def create_widgets(self):
        """Создание виджетов интерфейса"""
        # Основной контейнер
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Заголовок
        title_label = tk.Label(
            main_frame, 
            text="Угадай число", 
            font=("Arial", 20, "bold"),
            fg="#2c3e50"
        )
        title_label.pack(pady=(0, 10))
        
        # Информация о диапазоне
        self.range_label = tk.Label(
            main_frame,
            text=f"Диапазон: {self.min_number} - {self.max_number}",
            font=("Arial", 10),
            fg="#7f8c8d"
        )
        self.range_label.pack(pady=5)
        
        # Информация о попытках
        self.attempts_label = tk.Label(
            main_frame,
            text=f"Попыток осталось: {self.attempts_left}",
            font=("Arial", 12),
            fg="#34495e"
        )
        self.attempts_label.pack(pady=5)
        
        # Область для ввода числа
        input_frame = tk.Frame(main_frame)
        input_frame.pack(pady=15)
        
        tk.Label(
            input_frame,
            text="Ваше число:",
            font=("Arial", 11)
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.number_entry = tk.Entry(
            input_frame,
            font=("Arial", 12),
            width=10,
            justify=tk.CENTER
        )
        self.number_entry.pack(side=tk.LEFT)
        self.number_entry.bind("<Return>", lambda e: self.check_guess())
        
        # Кнопка проверки
        check_button = tk.Button(
            main_frame,
            text="Проверить",
            command=self.check_guess,
            font=("Arial", 11),
            bg="#3498db",
            fg="white",
            padx=15,
            pady=5,
            cursor="hand2"
        )
        check_button.pack(pady=10)
        
        # Кнопка новой игры
        new_game_button = tk.Button(
            main_frame,
            text="Новая игра",
            command=self.reset_game,
            font=("Arial", 10),
            bg="#2ecc71",
            fg="white",
            padx=10,
            pady=3
        )
        new_game_button.pack(pady=5)
        
        # Область для сообщений
        self.message_label = tk.Label(
            main_frame,
            text=f"Введите число от {self.min_number} до {self.max_number}",
            font=("Arial", 10),
            fg="#7f8c8d",
            wraplength=350
        )
        self.message_label.pack(pady=15)
        
        # Фокус на поле ввода
        self.number_entry.focus()
    
    def reset_game(self):
        """Сброс игры и начало новой"""
        try:
            # Генерация случайного числа в текущем диапазоне
            self.secret_number = random.randint(self.min_number, self.max_number)
            self.attempts_left = 10
            
            # Обновление меток
            if hasattr(self, 'attempts_label'):
                self.attempts_label.config(text=f"Попыток осталось: {self.attempts_left}")
            
            if hasattr(self, 'range_label'):
                self.range_label.config(text=f"Диапазон: {self.min_number} - {self.max_number}")
            
            if hasattr(self, 'message_label'):
                self.message_label.config(
                    text=f"Введите число от {self.min_number} до {self.max_number}"
                )
            
            # Очистка поля ввода и активация
            if hasattr(self, 'number_entry'):
                self.number_entry.delete(0, tk.END)
                self.number_entry.config(state='normal')
                self.number_entry.focus()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось начать новую игру: {e}")
    
    def check_guess(self):
        """Проверка введенного числа"""
        try:
            # Получение числа из поля ввода
            guess_text = self.number_entry.get().strip()
            
            if not guess_text:
                messagebox.showwarning("Внимание", "Введите число!")
                return
            
            guess = int(guess_text)
            
            # Проверка диапазона
            if guess < self.min_number or guess > self.max_number:
                messagebox.showwarning(
                    "Внимание", 
                    f"Число должно быть от {self.min_number} до {self.max_number}!"
                )
                self.number_entry.delete(0, tk.END)
                return
            
            # Уменьшение количества попыток
            self.attempts_left -= 1
            
            # Проверка числа
            if guess == self.secret_number:
                self.message_label.config(
                    text=f" Поздравляем! Вы угадали число {self.secret_number}!"
                )
                self.attempts_label.config(text=" Вы победили!")
                self.number_entry.config(state='disabled')
                messagebox.showinfo(
                    "Победа!", 
                    f"Поздравляем! Вы угадали число {self.secret_number}!"
                )
            elif guess < self.secret_number:
                self.message_label.config(
                    text=f"Число {guess} - Загаданное число БОЛЬШЕ"
                )
                self.attempts_label.config(text=f"Попыток осталось: {self.attempts_left}")
            else:
                self.message_label.config(
                    text=f"Число {guess} - Загаданное число МЕНЬШЕ"
                )
                self.attempts_label.config(text=f"Попыток осталось: {self.attempts_left}")
            
            # Проверка окончания попыток
            if self.attempts_left <= 0 and guess != self.secret_number:
                self.message_label.config(
                    text=f" Игра окончена! Загаданное число было: {self.secret_number}"
                )
                self.attempts_label.config(text=" Попытки закончились")
                self.number_entry.config(state='disabled')
                messagebox.showinfo(
                    "Конец игры", 
                    f"Попытки закончились! Загаданное число было: {self.secret_number}"
                )
            
            # Очистка поля ввода
            self.number_entry.delete(0, tk.END)
            
        except ValueError:
            messagebox.showerror("Ошибка", "Пожалуйста, введите целое число!")
            self.number_entry.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {e}")
    
    def on_closing(self):
        """Обработка закрытия окна"""
        if messagebox.askyesno("Выход", "Вы уверены, что хотите выйти?"):
            self.root.destroy()

def main():
    """Запуск приложения"""
    try:
        root = tk.Tk()
        app = GuessNumberGame(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Критическая ошибка", f"Приложение не может быть запущено: {e}")

if __name__ == "__main__":
    main()