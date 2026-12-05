# Quiz

**[English](#english) | [中文](#中文)**

---

## English

A desktop quiz game built with Python, Tkinter and Pillow. Play the ten-question animal quiz or create your own. The game interface is in Russian.

### Installation and launch

1. Install Python 3.8 or newer with Tkinter.
2. Open a terminal in the folder containing `main.py` and install Pillow.

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start the game.

   ```bash
   python main.py
   ```

### Playing and creating quizzes

| Button | Action |
|---|---|
| Пройти | Choose a quiz. Click one of the four answers for each question. The final screen shows your score. |
| Создать → Новая викторина | Enter a new name and add the first question to save the quiz. |
| Создать → Добавить вопрос | Choose an existing quiz and add a question. |
| Сохранить вопрос | Save the question, its four answers and the number of the correct answer (1–4). |

For a picture question, put the image in `images/` and enter its filename, including the extension. Leave the field blank for a text question. The animal quiz also works without the original photos. Its first question shows a text clue when the hamster photo is missing.

### Screenshots

**Answering a question**

<img src="images/quiz-question.png" width="320" alt="Answering a question">

**Adding a question**

<img src="images/quiz-editor.png" width="320" alt="Adding a question">

### Project files

| File | Purpose |
|---|---|
| `main.py` | Tkinter menus, question editor and score screen. |
| `utils.py` | Load quizzes and save questions to JSON. |
| `questions.json` | The animal quiz. |
| `quizzes.json` | Custom quizzes. Created when you save the first question in a new quiz. |
| `images/` | Pictures referenced by questions. |
| `requirements.txt` | Pillow dependency. |

---

## 中文

这是一个用 Python、Tkinter 和 Pillow 编写的桌面问答游戏。你可以挑战包含十道题的动物知识测验，也可以创建自己的测验。游戏界面使用俄语。

### 安装与运行

1. 安装带有 Tkinter 的 Python 3.8 或更高版本。
2. 在 `main.py` 所在的文件夹中打开终端，安装 Pillow。

   ```bash
   python -m pip install -r requirements.txt
   ```

3. 启动游戏。

   ```bash
   python main.py
   ```

### 答题与创建测验

| 按钮 | 功能 |
|---|---|
| Пройти | 选择测验，每道题从四个选项中选一个。答完后可查看得分。 |
| Создать → Новая викторина | 输入新测验的名称，添加并保存第一道题后即可创建测验。 |
| Создать → Добавить вопрос | 选择已有的测验并添加题目。 |
| Сохранить вопрос | 保存题目、四个选项和正确选项的序号（1–4）。 |

要给题目配图，请将图片放入 `images/` 文件夹，然后输入完整文件名（含扩展名）。纯文字题的图片栏留空即可。即使没有原来的照片，也可以完成动物知识测验。第一题缺少仓鼠照片时会显示文字提示。

### 界面截图

**回答问题**

<img src="images/quiz-question.png" width="320" alt="回答问题">

**添加题目**

<img src="images/quiz-editor.png" width="320" alt="添加题目">

### 项目文件

| 文件 | 用途 |
|---|---|
| `main.py` | 显示 Tkinter 菜单、题目编辑界面和得分。 |
| `utils.py` | 加载测验并将题目保存为 JSON。 |
| `questions.json` | 动物知识测验的题库。 |
| `quizzes.json` | 自定义测验。保存新测验的第一道题时自动创建。 |
| `images/` | 存放题目使用的图片。 |
| `requirements.txt` | 项目依赖 Pillow。 |

