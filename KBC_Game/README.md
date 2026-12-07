# Kaun Banega Crorepati (KBC) — Python CLI Game

A command-line trivia game inspired by **Kaun Banega Crorepati**, built in pure Python with zero external dependencies. Play through 16 prize levels from **₹1,000** up to **₹7,00,00,000**, complete with randomized question pools, guaranteed prize milestones, and three classic lifelines.

---

## Features

- **16 Prize Levels (₹1,000 to ₹7 Crore):** Progressively harder questions spanning general knowledge, science, history, geography, and computer science.
- **80-Question Pool (5 per level):** Uses Python's `random` module so questions vary across playthroughs instead of repeating the same set.
- **3 Lifelines (One-Time Use Each):**
  - **50-50:** Randomly removes two incorrect options and restricts input to the two remaining choices.
  - **Phone a Friend:** Displays a curated hint for the current question.
  - **Flip Question:** Replaces the current question with a different random question from the same prize level.
- **Safe Milestones & Quit Option:**
  - Safe checkpoints at **Level 5 (₹10,000)** and **Level 10 (₹3,20,000)**.
  - Quit at any level to walk away with your current winnings.
- **Clean Terminal UI:** Automatically clears the screen between levels (`os.system`) and validates all user inputs.

---

## Prize Ladder & Milestones

| Level | Prize Money | Safe Milestone |
| :---: | :---: | :---: |
| 1 | ₹1,000 | — |
| 2 | ₹2,000 | — |
| 3 | ₹3,000 | — |
| 4 | ₹5,000 | — |
| **5** | **₹10,000** | **Milestone 1** |
| 6 | ₹20,000 | — |
| 7 | ₹40,000 | — |
| 8 | ₹80,000 | — |
| 9 | ₹1,60,000 | — |
| **10** | **₹3,20,000** | **Milestone 2** |
| 11 | ₹6,40,000 | — |
| 12 | ₹12,50,000 | — |
| 13 | ₹25,00,000 | — |
| 14 | ₹50,00,000 | — |
| 15 | ₹1,00,00,000 | — |
| **16** | **₹7,00,00,000** | **Jackpot** |

---

## How to Run

### Prerequisites
- Python 3.x (uses only built-in modules: `random` and `os`)

### Steps
1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run the Python script with `python` (or `python3`).

---

## Controls

During each question, choose an action:
- **`A`** — Lock in an answer (`A`, `B`, `C`, or `D`)
- **`B`** — Use an available lifeline (`1` for 50-50, `2` for Phone a Friend, `3` for Flip Question)
- **`C`** — Quit the game and take home the prize won on the previous level

---

## Tech Stack

- **Language:** Python 3
- **Standard Libraries:** `random`, `os`