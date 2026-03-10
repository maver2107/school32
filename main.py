import tkinter as tk
import random
import time


class MultiplicationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Математический тест")

        self.score = 0
        self.question_count = 0
        self.start_time = 0

        self.operation = "*"
        self.total_questions = 10
        self.range_from = 1
        self.range_to = 9

        self.show_settings()

    # ---------------- НАСТРОЙКИ ----------------

    def show_settings(self):
        self.clear_window()

        tk.Label(self.root, text="Настройки теста", font=("Arial", 18)).pack(pady=10)

        # операция
        tk.Label(self.root, text="Операция").pack()
        self.operation_var = tk.StringVar(value="*")
        tk.OptionMenu(self.root, self.operation_var, "+", "-", "*", "/").pack()

        # количество вопросов
        tk.Label(self.root, text="Количество вопросов").pack()
        self.questions_entry = tk.Entry(self.root)
        self.questions_entry.insert(0, "10")
        self.questions_entry.pack()

        # диапазон
        tk.Label(self.root, text="Числа от").pack()
        self.from_entry = tk.Entry(self.root)
        self.from_entry.insert(0, "1")
        self.from_entry.pack()

        tk.Label(self.root, text="до").pack()
        self.to_entry = tk.Entry(self.root)
        self.to_entry.insert(0, "9")
        self.to_entry.pack()

        tk.Button(self.root, text="Начать тест", command=self.start_quiz).pack(pady=15)

    def start_quiz(self):
        try:
            self.operation = self.operation_var.get()
            self.total_questions = int(self.questions_entry.get())
            self.range_from = int(self.from_entry.get())
            self.range_to = int(self.to_entry.get())
        except ValueError:
            return

        self.score = 0
        self.question_count = 0

        self.show_quiz()

    # ---------------- ТЕСТ ----------------

    def show_quiz(self):
        self.clear_window()

        self.question_text = tk.StringVar()
        self.result_text = tk.StringVar()

        self.question_label = tk.Label(self.root, textvariable=self.question_text, font=("Arial", 16))
        self.question_label.pack(pady=20)

        self.answer_entry = tk.Entry(self.root, font=("Arial", 14))
        self.answer_entry.pack(pady=10)
        self.answer_entry.bind("<Return>", lambda event: self.check_answer())

        self.submit_button = tk.Button(self.root, text="Ответить", command=self.check_answer)
        self.submit_button.pack(pady=10)

        self.result_label = tk.Label(self.root, textvariable=self.result_text, font=("Arial", 16))
        self.result_label.pack(pady=20)

        self.next_question()

    # ---------------- ЛОГИКА ----------------

    def generate_question(self):
        a = random.randint(self.range_from, self.range_to)
        b = random.randint(self.range_from, self.range_to)

        if self.operation == "/":
            result = random.randint(self.range_from, self.range_to)
            a = b * result

        return a, b

    def next_question(self):
        self.num1, self.num2 = self.generate_question()
        self.question_text.set(f"Сколько будет {self.num1} {self.operation} {self.num2}?")
        self.start_time = time.time()

    def calculate_correct_answer(self):
        if self.operation == "+":
            return self.num1 + self.num2
        if self.operation == "-":
            return self.num1 - self.num2
        if self.operation == "*":
            return self.num1 * self.num2
        if self.operation == "/":
            return self.num1 // self.num2

    def check_answer(self):
        try:
            user_answer = int(self.answer_entry.get())
            correct = self.calculate_correct_answer()

            time_taken = time.time() - self.start_time

            if user_answer == correct:
                self.result_text.set(f"✓ ({time_taken:.2f} сек)")
                self.result_label.config(fg="green")
                self.score += 1
            else:
                self.result_text.set(f"✗ Правильно: {correct} ({time_taken:.2f} сек)")
                self.result_label.config(fg="red")

            self.answer_entry.delete(0, tk.END)

            self.question_count += 1

            if self.question_count < self.total_questions:
                self.next_question()
            else:
                self.end_quiz()

        except ValueError:
            self.result_text.set("Введите число")

    # ---------------- КОНЕЦ ----------------

    def end_quiz(self):
        grade = self.calculate_grade()

        self.clear_window()

        result = (
            f"Правильных ответов: {self.score}/{self.total_questions}\n"
            f"Оценка: {grade}"
        )

        tk.Label(self.root, text=result, font=("Arial", 16)).pack(pady=20)

        tk.Button(self.root, text="Новый тест", command=self.show_settings).pack(pady=10)

    def calculate_grade(self):
        if self.score >= self.total_questions * 0.9:
            return 5
        elif self.score >= self.total_questions * 0.7:
            return 4
        elif self.score >= self.total_questions * 0.4:
            return 3
        return 2

    # ---------------- УТИЛИТА ----------------

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("500x350")
    app = MultiplicationApp(root)
    root.mainloop()