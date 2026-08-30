# ⚡ NeonCalc Pro

A modern, stylish, and feature-packed desktop calculator built with Python and **CustomTkinter**. Designed with a clean UI, dark/light theme support, advanced mathematical functions, smart backspace, and a searchable history panel.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat&logo=python)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-blueviolet)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- 🎨 **Modern & Stylish UI**: Built using CustomTkinter with smooth rounded edges and clean layouts.
- 🌓 **Light & Dark Mode**: Seamlessly switch between dark and light themes with a single tap.
- 🎨 **Color-Coded Operators**: Distinct color coding for basic operations, scientific functions, and controls.
- 📑 **Dual Modes (Tabs)**:
  - **Standard**: Core arithmetic, constants, and basic trigonometric functions.
  - **Scientific**: Advanced math including powers ($x^2, x^3, x^n$), nth-roots ($\sqrt{}, \sqrt[3]{}$), inverse trig ($\arcsin, \arccos, \arctan$), logarithms ($\ln, \log$), factorials ($n!$), and unit conversions ($\text{rad}, \text{deg}$).
- 📜 **Searchable History**: Automatic session logging with live search to quickly find past calculations.
- 💡 **Interactive Calculations**: Click any result in the history sidebar to load it back into the main screen.
- ⌫ **Smart Backspace**: Deletes full function names (e.g., `sin(`, `sqrt(`) in one click rather than letter-by-letter.
- ⌨️ **Keyboard Support**: Native support for `Backspace` and `Enter` key presses.

---

## 🛠️ Installation & Setup

### Prerequisites
Make sure you have Python installed. Install the required dependency:

```bash
pip install customtkinter
