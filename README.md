# 🔐 Password Toolkit

A clean, zero-dependency Python CLI tool built collaboratively to **generate cryptographically secure passwords** and **evaluate password strength** with entropy estimation and pattern detection.

## ✨ Features

- **Secure Password Generator** — Uses Python's `secrets` module (CSPRNG) with customizable length (`4–128`), count (`1–10`), and character categories.
- **Guaranteed Diversity** — Ensures at least one character from each selected category before cryptographically shuffling.
- **Strength Analyzer (`0–100`)** — Scores length, character variety, and estimated entropy in bits.
- **Pattern & Keyboard Detection** — Flags common passwords, repeated characters (`aaaa`), sequences (`1234`, `abcd`), and keyboard walks (`QWERTY` & `AZERTY`).

## 📁 Project Structure

```text
password-toolkit/
├── generator.py   # Part 1: Secure password generation (Molka Kadri)
├── checker.py     # Part 2: Strength analysis & CLI report (Eya ibn ammar)
├── main.py        # CLI menu & module integration
├── .gitignore
└── README.md
## 🚀 How to Run

### Prerequisites
- **Python 3** installed (no external libraries required).

### Option 1: Using Git
```bash
git clone [https://github.com/MolkaKadri/password-toolkit.git](https://github.com/MolkaKadri/password-toolkit.git)
cd password-toolkit
python main.py
```
*(On Linux/macOS, use `python3 main.py`.)*

### Option 2: Download ZIP (without Git)
1. Click the green **`<> Code`** button above, then **`Download ZIP`**.
2. Extract the folder and open a terminal inside it.
3. Run `python main.py`.
