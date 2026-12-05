import json
from pathlib import Path

folder = Path(__file__).resolve().parent


# Load the animal quiz and any saved quizzes.
# 加载动物知识测验和已保存的测验。
def load_quizzes():
    with (folder / "questions.json").open(encoding="utf-8") as file:
        quizzes = {"Животные": json.load(file)}
    if (folder / "quizzes.json").exists():
        with (folder / "quizzes.json").open(encoding="utf-8") as file:
            quizzes.update(json.load(file))
    return quizzes


# Save the question with the other questions in this quiz.
# 将新题目与该测验的其他题目一起保存。
def save_question(quizzes, name, title, answers, correct, image):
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
    temp = file.with_suffix(".tmp")
    with temp.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    temp.replace(file)
    quizzes[name] = items
