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
    style GEN fill:#0369A1,stroke:#38BDF8,stroke-width:2px,
