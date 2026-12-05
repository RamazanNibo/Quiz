import json
import tkinter
from pathlib import Path
from tkinter import messagebox
from PIL import Image, ImageTk

folder = Path(__file__).resolve().parent
quizzes = {}
questions = {}
result = 0


def read(file):
    with file.open("r", encoding="utf-8") as f:
        return json.load(f)


def clear():
    for i in frame.winfo_children():
        i.destroy()


def button(text, command):
    tkinter.Button(frame, text=text, command=command, font="Georgia 12 bold",
                   bg="steelblue", fg="white").pack(fill="x", pady=3)


def entry(text):
    tkinter.Label(frame, text=text, font="Georgia 10", bg="lightblue").pack()
    field = tkinter.Entry(frame, width=36)
    field.pack(pady=2)
    return field


def menu():
    clear()
    button("Создать", create_quiz)
    button("Пройти", choose)
    button("Добавить вопрос", lambda: choose(True))


def choose(edit=False):
    clear()
    tkinter.Label(frame, text="Выберите викторину", font="Georgia 13 bold",
                  bg="lightblue", fg="navy").pack(pady=5)
    names = tkinter.Listbox(frame, font="Georgia 12", width=32, height=10)
    names.pack()
    for name in quizzes:
        names.insert("end", name)
    names.selection_set(0)

    def select():
        if names.curselection():
            name = names.get(names.curselection()[0])
            if edit:
                create(name)
            else:
                start(name)

    button("Выбрать", select)
    button("В меню", menu)


def create_quiz():
    clear()
    title = entry("Название новой викторины")

    def next_question():
        name = title.get().strip()
        if not name or name in quizzes:
            messagebox.showinfo("Викторина", "Введите новое название.")
            return
        create(name)

    button("Добавить первый вопрос", next_question)
    button("В меню", menu)


def create(name):
    clear()
    t = entry("Введите вопрос")
    a1 = entry("Первый вариант ответа")
    a2 = entry("Второй вариант ответа")
    a3 = entry("Третий вариант ответа")
    a4 = entry("Четвёртый вариант ответа")
    a5 = entry("Номер правильного ответа (1–4)")
    img = entry("Имя файла из папки images (необязательно)")
    button("Сохранить вопрос", lambda: save(name, t, a1, a2, a3, a4, a5, img))
    button("В меню", menu)


def save(name, t, a1, a2, a3, a4, a5, img):
    title = t.get().strip()
    answers = [a.get().strip() for a in (a1, a2, a3, a4)]
    correct = a5.get().strip()
    image = img.get().strip()
    if not title or not all(answers) or len(set(answers)) != 4:
        messagebox.showinfo("Викторина", "Введите вопрос и четыре разных ответа.")
        return
    if correct not in ["1", "2", "3", "4"]:
        messagebox.showinfo("Викторина", "Укажите номер правильного ответа от 1 до 4.")
        return
    if image:
        if Path(image).name != image:
            messagebox.showinfo("Викторина", "Введите только имя файла из папки images.")
            return
        try:
            with Image.open(folder / "images" / image) as picture:
                picture.verify()
        except (OSError, ValueError):
            messagebox.showinfo("Викторина", "Не удалось открыть картинку в папке images.")
            return

    items = quizzes.get(name, {}).copy()
    n = max((int(i) for i in items), default=0) + 1
    items[str(n)] = {"title": title, "image": image, "answers": answers,
                     "canswer": answers[int(correct) - 1]}
    if name == "Животные":
        file = folder / "questions.json"
        data = items
    else:
        file = folder / "quizzes.json"
        data = {key: quizzes[key] for key in quizzes if key != "Животные"}
        data[name] = items
    try:
        temp = file.with_suffix(".tmp")
        with temp.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        temp.replace(file)
    except OSError:
        messagebox.showerror("Викторина", "Не удалось сохранить вопрос. Проверьте доступ к папке.")
        return
    quizzes[name] = items
    clear()
    tkinter.Label(frame, text="Вопрос сохранён", font="Georgia 13 bold",
                  bg="lightblue", fg="navy").pack(pady=8)
    button("Добавить ещё вопрос", lambda: create(name))
    button("Пройти викторину", lambda: start(name))
    button("В меню", menu)


def start(name):
    global result, questions
    result = 0
    questions = [quizzes[name][key] for key in sorted(quizzes[name], key=int)]
    if questions:
        quest(0)
    else:
        messagebox.showinfo("Викторина", "В этой викторине пока нет вопросов.")


def quest(n):
    clear()
    question = questions[n]
    title = question["title"]
    if question["image"]:
        try:
            with Image.open(folder / "images" / question["image"]) as image:
                image.thumbnail((200, 200))
                tk_image = ImageTk.PhotoImage(image)
            label = tkinter.Label(frame, image=tk_image, bg="lightblue")
            label.image = tk_image
            label.pack(pady=4)
        except OSError:
            title = question.get("text_title", title)
    tkinter.Label(frame, text=title, font="Georgia 13 bold",
                  bg="lightblue", fg="navy", wraplength=360).pack(pady=5)
    for answer in question["answers"]:
        tkinter.Button(frame, text=answer, command=lambda a=answer: res(n, a),
                       font="Georgia 11", bg="white", fg="navy",
                       wraplength=330).pack(fill="x", pady=2)


def res(n, ans):
    global result
    if questions[n]["canswer"] == ans:
        result += 1
    if n + 1 < len(questions):
        quest(n + 1)
    else:
        clear()
        tkinter.Label(frame, text=f"Результат: {result} из {len(questions)}",
                      font="Georgia 20 bold", bg="lightblue", fg="navy").pack(pady=20)
        button("В меню", menu)


if __name__ == "__main__":
    window = tkinter.Tk()
    window.title("Викторина")
    window.geometry("400x500")
    window["bg"] = "lightblue"
    frame = tkinter.Frame(window, bg="lightblue")
    frame.pack(pady=8)
    quizzes["Животные"] = read(folder / "questions.json")
    if (folder / "quizzes.json").exists():
        quizzes.update(read(folder / "quizzes.json"))
    menu()
    window.mainloop()

