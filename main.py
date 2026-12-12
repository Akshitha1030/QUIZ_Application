
import tkinter as tk
from tkinter import messagebox
import json
import os

DATA_FILE = "results.json"

QUESTIONS = [
    {
        "question": "Who created Python?",
        "options": ["James Gosling", "Guido van Rossum",
                    "Dennis Ritchie", "Bjarne Stroustrup"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["function", "define", "def", "fun"],
        "answer": "def"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["int", "str", "list", "bool"],
        "answer": "bool"
    },
    {
        "question": "Which symbol starts a comment in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": "#"
    },
    {
        "question": "Which method adds an item to a list?",
        "options": ["add()", "insert_end()", "append()", "push()"],
        "answer": "append()"
    }
]


def load_results():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_result(score):
    results = load_results()
    results.append({
        "score": score,
        "total": len(QUESTIONS),
        "percentage": round(score / len(QUESTIONS) * 100, 2)
    })

    with open(DATA_FILE, "w") as file:
        json.dump(results, file, indent=4)


class QuizApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Quiz Application")
        self.root.geometry("650x480")
        self.root.configure(bg="#F2F5FA")
        self.index = 0
        self.score = 0
        self.selected = tk.StringVar()
        self.show_home()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_window()

        tk.Label(
            self.root, text="PYTHON QUIZ APPLICATION",
            font=("Arial", 23, "bold"),
            bg="#F2F5FA", fg="#243B64"
        ).pack(pady=55)

        tk.Label(
            self.root,
            text="Test your Python programming knowledge!",
            font=("Arial", 13), bg="#F2F5FA"
        ).pack(pady=10)

        tk.Button(
            self.root, text="Start Quiz",
            font=("Arial", 14, "bold"),
            bg="#315EAA", fg="white",
            command=self.start_quiz
        ).pack(pady=20)

        tk.Button(
            self.root, text="View Score Dashboard",
            command=self.show_dashboard
        ).pack(pady=5)

    def start_quiz(self):
        self.index = 0
        self.score = 0
        self.show_question()

    def show_question(self):
        self.clear_window()
        self.selected.set("")
        item = QUESTIONS[self.index]

        tk.Label(
            self.root,
            text=f"Question {self.index + 1} of {len(QUESTIONS)}",
            font=("Arial", 12), bg="#F2F5FA", fg="#315EAA"
        ).pack(pady=20)

        tk.Label(
            self.root, text=item["question"],
            font=("Arial", 15, "bold"),
            wraplength=570, bg="#F2F5FA"
        ).pack(pady=15)

        for option in item["options"]:
            tk.Radiobutton(
                self.root, text=option,
                variable=self.selected, value=option,
                font=("Arial", 12), bg="#F2F5FA",
                anchor="w", width=35
            ).pack(pady=5)

        label = (
            "Finish Quiz"
            if self.index == len(QUESTIONS) - 1
            else "Next Question"
        )

        tk.Button(
            self.root, text=label,
            font=("Arial", 12, "bold"),
            bg="#315EAA", fg="white",
            command=self.next_question
        ).pack(pady=25)

    def next_question(self):
        if not self.selected.get():
            messagebox.showwarning(
                "Select an Answer",
                "Please select an option first."
            )
            return

        if self.selected.get() == QUESTIONS[self.index]["answer"]:
            self.score += 1

        self.index += 1

        if self.index < len(QUESTIONS):
            self.show_question()
        else:
            save_result(self.score)
            self.show_result()

    def show_result(self):
        self.clear_window()
        percentage = self.score / len(QUESTIONS) * 100

        tk.Label(
            self.root, text="QUIZ COMPLETED!",
            font=("Arial", 23, "bold"),
            bg="#F2F5FA", fg="#243B64"
        ).pack(pady=40)

        tk.Label(
            self.root,
            text=f"Your Score: {self.score}/{len(QUESTIONS)}",
            font=("Arial", 19, "bold"), bg="#F2F5FA"
        ).pack(pady=10)

        tk.Label(
            self.root, text=f"Percentage: {percentage:.2f}%",
            font=("Arial", 16), bg="#F2F5FA"
        ).pack(pady=10)

        tk.Button(
            self.root, text="Back to Home",
            command=self.show_home
        ).pack(pady=15)

        tk.Button(
            self.root, text="View Dashboard",
            command=self.show_dashboard
        ).pack(pady=5)

    def show_dashboard(self):
        results = load_results()
        window = tk.Toplevel(self.root)
        window.title("Score Dashboard")
        window.geometry("450x400")

        tk.Label(
            window, text="SCORE DASHBOARD",
            font=("Arial", 19, "bold")
        ).pack(pady=20)

        if not results:
            tk.Label(
                window, text="No quiz attempts recorded yet."
            ).pack(pady=20)
            return

        attempts = len(results)
        best = max(item["score"] for item in results)
        average = sum(
            item["percentage"] for item in results
        ) / attempts

        tk.Label(
            window, text=f"Total Attempts: {attempts}"
        ).pack(pady=5)

        tk.Label(
            window,
            text=f"Best Score: {best}/{len(QUESTIONS)}"
        ).pack(pady=5)

        tk.Label(
            window, text=f"Average Percentage: {average:.2f}%"
        ).pack(pady=5)

        tk.Label(
            window, text="Previous Attempts",
            font=("Arial", 13, "bold")
        ).pack(pady=10)

        for number, item in enumerate(results, start=1):
            tk.Label(
                window,
                text=(
                    f"Attempt {number}: "
                    f"{item['score']}/{item['total']} "
                    f"({item['percentage']:.2f}%)"
                )
            ).pack(pady=3)


if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApplication(root)
    root.mainloop()

