<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,55:0284C7,100:2DD4BF&height=205&section=header&text=%F0%9F%94%90%20Password%20Toolkit&fontSize=44&fontColor=F8FAFC&desc=CSPRNG%20Generator%20%E2%80%A2%20Entropy%20Analyzer%20%E2%80%A2%20Zero%20Dependencies&descSize=16&descAlignY=66&animation=fadeIn" alt="Password Toolkit Banner" width="100%" />

<br />

[![Python](https://img.shields.io/badge/Python-3.x-0F172A?style=for-the-badge&logo=python&logoColor=38BDF8)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-0284C7?style=for-the-badge&labelColor=0F172A)](#project-structure)
[![Security](https://img.shields.io/badge/CSPRNG-secrets%20module-2563EB?style=for-the-badge&labelColor=0F172A)](#overview)
[![Keyboard](https://img.shields.io/badge/Layouts-QWERTY%20%26%20AZERTY-0284C7?style=for-the-badge&labelColor=0F172A)](#scoring-engine)
[![Contributors](https://img.shields.io/badge/Contributors-2-2DD4BF?style=for-the-badge&labelColor=0F172A&logo=github&logoColor=38BDF8)](#team)

[![Stars](https://img.shields.io/github/stars/MolkaKadri/password-toolkit?style=flat-square&color=38BDF8&labelColor=0F172A)](https://github.com/MolkaKadri/password-toolkit/stargazers)
[![Repo Size](https://img.shields.io/github/repo-size/MolkaKadri/password-toolkit?style=flat-square&color=0284C7&labelColor=0F172A)](https://github.com/MolkaKadri/password-toolkit)
[![Last Commit](https://img.shields.io/github/last-commit/MolkaKadri/password-toolkit?style=flat-square&color=2DD4BF&labelColor=0F172A)](https://github.com/MolkaKadri/password-toolkit/commits/main)

<p>
  <a href="#overview">Overview</a> •
  <a href="#features">Features</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#scoring-engine">Scoring</a> •
  <a href="#demo">Demo</a> •
  <a href="#project-structure">Structure</a> •
  <a href="#team">Team</a> •
  <a href="#how-to-run"><strong>🚀 How to Run</strong></a>
</p>

</div>

---

<a id="overview"></a>

## 🧭 <img src="https://img.shields.io/badge/01-OVERVIEW-0284C7?style=for-the-badge&labelColor=0F172A" alt="Overview" height="28" align="absmiddle" />

**Password Toolkit** is a modular, zero-dependency Python CLI engineered for two everyday security tasks: **generating cryptographically strong passwords** and **auditing password resilience** with entropy estimation and predictable-pattern detection. Built collaboratively with clean separation of concerns between generation (`generator.py`) and security analysis (`checker.py`).

> [!NOTE]
> **🛡️ Why `secrets` instead of `random`?**
> Python's standard `random` module uses the Mersenne Twister PRNG, which is built for simulations and is **not** cryptographically secure. This toolkit relies exclusively on `secrets` (CSPRNG) and `secrets.SystemRandom()` for unbiased, OS-backed randomness.

---

<a id="features"></a>

## ✨ <img src="https://img.shields.io/badge/02-FEATURES-0284C7?style=for-the-badge&labelColor=0F172A" alt="Features" height="28" align="absmiddle" />

| Capability | Description |
| :--- | :--- |
| **🔑 CSPRNG Generation** | Customizable length (`4–128`), batch count (`1–10`), and toggleable character pools (`a-z`, `A-Z`, `0-9`, symbols). |
| **🎯 Guaranteed Diversity** | Forces at least one character from every enabled pool before performing a cryptographic shuffle. |
| **📊 0–100 Strength Scoring** | Evaluates length, pool diversity, and estimated entropy with actionable improvement tips. |
| **🔍 Pattern & Walk Detection** | Flags repeated runs (`aaaa`), ascending/descending sequences (`1234`, `dcba`), common weak passwords, and keyboard walks across **both `QWERTY` and `AZERTY`** layouts. |
| **⚡ Instant Visual Feedback** | Renders a clean CLI progress bar, entropy in bits, and human-readable security ratings. |
| **🛡️ Input Guardrails** | Robust validation with sensible defaults — no crashes on typos or out-of-range inputs. |

---

<a id="architecture"></a>

## 🏗️ <img src="https://img.shields.io/badge/03-ARCHITECTURE-0284C7?style=for-the-badge&labelColor=0F172A" alt="Architecture" height="28" align="absmiddle" />

Each generated password is automatically routed through the checker module so users immediately see its score, entropy, and security rating.

```mermaid
flowchart LR
    CLI["🖥️ main.py<br/>CLI Menu & Input Validation"]
    GEN["🔑 generator.py<br/>CSPRNG Password Engine"]
    CHK["🔍 checker.py<br/>Entropy & Pattern Analyzer"]
    OUT["📊 CLI Report<br/>Score Bar · Bits · Tips"]

    CLI -->|Option 1: Generate| GEN
    GEN -->|Auto-audit| CHK
    CLI -->|Option 2: Check| CHK
    CHK --> OUT

    style CLI fill:#0F172A,stroke:#38BDF8,stroke-width:2px,color:#F8FAFC
    style GEN fill:#0369A1,stroke:#38BDF8,stroke-width:2px,color:#F8FAFC
    style CHK fill:#0284C7,stroke:#2DD4BF,stroke-width:2px,color:#F8FAFC
    style OUT fill:#2DD4BF,stroke:#0F172A,stroke-width:2px,color:#0F172A
```

---

<a id="scoring-engine"></a>

## 🧮 <img src="https://img.shields.io/badge/04-SCORING%20ENGINE-0284C7?style=for-the-badge&labelColor=0F172A" alt="Scoring Engine" height="28" align="absmiddle" />

Password entropy is estimated from password length $L$ and the effective character pool size $N$ (up to $26 + 26 + 10 + 26 = 88$ symbols):

$${\color{#38BDF8}H = L \times \log_2(N)}$$

<details>
<summary><b>Click to inspect the exact 0–100 scoring weights & penalties</b></summary>

<br />

| Category | Condition | Points |
| :--- | :--- | :---: |
| **Length** *(max 30)* | `16+` / `12–15` / `8–11` / `<8` chars | `+30` / `+24` / `+15` / `+5` |
| **Character Variety** *(max 55)* | Lowercase (`a-z`) | `+10` |
| | Uppercase (`A-Z`) | `+15` |
| | Digits (`0-9`) | `+15` |
| | Symbols (`!@#$...`) | `+15` |
| **Entropy Bonus** *(max 15)* | `≥80` / `≥60` / `≥40` bits | `+15` / `+10` / `+5` |
| **Penalties** | 4+ repeated characters in a row | `-15` |
| | Sequential runs (`1234`, `abcd`) or `QWERTY`/`AZERTY` walks | `-10` |
| | Found in common weak passwords list | Capped at `15` |

**Rating Scale:** 🟢 `80–100` Very Strong · 🔵 `60–79` Strong · 🟡 `40–59` Medium · 🔴 `0–39` Weak

</details>

---

<a id="demo"></a>

## 💻 <img src="https://img.shields.io/badge/05-DEMO-0284C7?style=for-the-badge&labelColor=0F172A" alt="Demo" height="28" align="absmiddle" />

**Option 1 — Generate Strong Password**

```text
--- Generate Password ---
Length (4-128) [default 16]:
How many passwords (1-10) [default 1]:
Include uppercase (A-Z)? [Y/n]:
Include lowercase (a-z)? [Y/n]:
Include digits (0-9)? [Y/n]:
Include symbols (!@#$...)? [Y/n]:

  Password : K9#mP2$vL8@xQ4!r
  Strength : [████████████████████] 100/100 (Very Strong)
  Entropy  : ~103.4 bits
  Tips     : Great password! Keep it unique for each account.
```

**Option 2 — Audit an Existing Password**

```text
--- Check Password Strength ---
Enter a password to evaluate: hello1234
  Strength : [███████░░░░░░░░░░░░░] 35/100 (Weak)
  Entropy  : ~46.5 bits
  Tips     :
    - Use 12+ characters for stronger protection.
    - Add uppercase letters (A-Z).
    - Add special symbols (e.g. !@#$%&*).
    - Avoid sequential patterns (e.g. 1234, abcd, azerty, qwerty).
```

---

<a id="project-structure"></a>

## 📁 <img src="https://img.shields.io/badge/06-PROJECT%20STRUCTURE-0284C7?style=for-the-badge&labelColor=0F172A" alt="Project Structure" height="28" align="absmiddle" />

```text
password-toolkit/
├── generator.py    # Part 1 — Secure password generation (CSPRNG + pool rules)
├── checker.py      # Part 2 — Strength scoring, entropy & pattern detection
├── main.py         # Interactive CLI menu & module integration
├── .gitignore      # Keeps cache, venv & editor artifacts out of Git
└── README.md       # Project documentation
```

---

<a id="team"></a>

## 👥 <img src="https://img.shields.io/badge/07-TEAM-0284C7?style=for-the-badge&labelColor=0F172A" alt="Team" height="28" align="absmiddle" />

Built with a **feature-branch & Pull Request** workflow so every module stays cleanly reviewed and attributed.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/MolkaKadri">
        <img src="https://github.com/MolkaKadri.png?size=96" width="84" alt="Molka Kadri" />
        <br />
        <sub><b>Molka Kadri</b></sub>
      </a>
      <br />
      <code>@MolkaKadri</code>
      <br /><br />
      <sub><b>Part 1 — Core & Generator</b><br />Repo setup (<code>.gitignore</code>), CSPRNG engine (<code>generator.py</code>), CLI menu & input validation (<code>main.py</code>)</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eyaibnammar">
        <img src="https://github.com/eyaibnammar.png?size=96" width="84" alt="Eya Ibn Ammar" />
        <br />
        <sub><b>Eya Ibn Ammar</b></sub>
      </a>
      <br />
      <code>@eyaibnammar</code>
      <br /><br />
      <sub><b>Part 2 — Strength Analyzer</b><br />Entropy calculation, pattern & keyboard-walk detection (<code>checker.py</code>), CLI report integration (<code>main.py</code>)</sub>
    </td>
  </tr>
</table>

---

<a id="how-to-run"></a>

## 🚀 <img src="https://img.shields.io/badge/08-HOW%20TO%20RUN-2563EB?style=for-the-badge&labelColor=0F172A" alt="How to Run" height="28" align="absmiddle" />

> [!TIP]
> Requires **Python 3.x** only — no `pip install` needed.

### Option 1 — Clone with Git
```bash
git clone [https://github.com/MolkaKadri/password-toolkit.git](https://github.com/MolkaKadri/password-toolkit.git)
cd password-toolkit
python main.py
```

### Option 2 — Download ZIP (no Git required)
1. Click the green **`<> Code`** button at the top of this repository and select **`Download ZIP`**.
2. Extract the archive and open a terminal inside the `password-toolkit-main` folder.
3. Run:
```bash
python main.py
```

<details>
<summary><b>Troubleshooting (<code>python</code> command not found)</b></summary>

<br />

- On **macOS / Linux**, run `python3 main.py` instead.
- On **Windows**, if `python` is not recognized, try `py main.py`.

</details>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,55:0284C7,100:2DD4BF&height=95&section=footer" width="100%" alt="Footer Wave" />
