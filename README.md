# 🧠 Terminal Quiz Game

A simple terminal-based quiz game in Python where users answer multiple-choice questions, earn points, and track their high scores. Inspired by trivia formats like *Who Wants to Be a Millionaire?*

---

## 📋 Features

* ✅ 20 well-structured multiple-choice questions
* 🎯 Prize money increases with question difficulty
* 🏆 Tracks and stores your high score (most correct answers)
* 🧪 Input validation for user answers (A, B, C, or D only)
* 🔁 Replayable and simple to run in the terminal

---

## 🚀 Getting Started

### Requirements

* Python 3.6 or higher

### How to Run

1. Clone the repository:

```bash
git clone https://github.com/khan6400/quiz-game.git
cd quiz-game
```

2. Run the Python file:

```bash
python main.py
```

---

## 🧱 Project Structure

```plaintext
quiz-game/
├── main.py                # Main file to run the game
├── questions.py           # Contains the list of quiz questions
├── highscore.txt          # Auto-generated file to store the high score
└── README.md              # Documentation
```

---

## 🧑‍💻 Code Overview

### Main Functions

#### `user_input()`

Prompts the user for an answer and ensures it’s one of: `A`, `B`, `C`, or `D`.

#### `game_logic()`

Runs the core game loop:

* Loads questions
* Prompts user input
* Updates score and high score
* Stops on first incorrect answer

#### `final_output(score)`

Displays win/lose messages depending on score.

#### `high_score_save(high_score)`

Reads and updates `highscore.txt` file if current score is a new high.

#### `load_questions()`

Contains 20 questions with increasing difficulty and prize values.

---

## 🧠 Sample Questions Format

Each question in `questions.py` is a dictionary like this:

```python
{
    "question": "What is the capital city of Brazil?",
    "options": ["A. Rio de Janeiro", "B. São Paulo", "C. Brasília", "D. Salvador"],
    "correct": "C",
    "difficulty": 4,
    "prize": 2500
}
```

---

## 💡 Customization

You can modify or add more questions in the `load_questions()` function inside `questions.py`.
Make sure to follow the dictionary format shown above.

---

## 📝 Future Improvements

* Add a GUI using Tkinter or PyQt
* Add support for user profiles
* Add categories (e.g., Science, History, Pop Culture)
* Add lifelines or hints

---

## 📄 License

This project is open-source and free to use under the MIT License.

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

---

## 🙋‍♂️ Author

Developed by [khan6400](https://github.com/khan6400)

---

Would you like me to help you turn this into actual `README.md` text or add badges/images?
