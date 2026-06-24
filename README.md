# Temperature Converter Desktop Application

An elegant, modern desktop application built using Python and CustomTkinter to convert temperatures between Celsius, Fahrenheit, and Kelvin scales in real-time. Created as part of the **Skillcraft Technology Software Development Internship (Task 01)**.

## 🌟 Features

* **Dynamic Real-Time Conversion**: Converts temperature values instantly as you type or switch source scales.
* **Modern Dark UI (Glassmorphic)**: Features a custom temperature-themed translucent background gradient and styled, rounded controls.
* **Multi-Scale Support**: Seamlessly converts between Celsius (°C), Fahrenheit (°F), and Kelvin (K).
* **Physical Boundary Protection**: Automatically flags and warns the user if a entered temperature falls below absolute zero (`-273.15 °C`, `-459.67 °F`, or `0 K`).
* **Input Validation**: Safe text parsing that catches non-numeric inputs and displays helper alerts.

---

## 📸 Preview

![App Preview](screenshot.png)

---

## 🛠️ Tech Stack

* **Language**: Python 3.13+ / 3.14+
* **GUI Library**: [CustomTkinter](https://github.com/tomsimpson/CustomTkinter) (for modern, high-DPI desktop widgets)
* **Image Processing**: [Pillow](https://python-pillow.org/) (for rendering the translucent background gradient)

---

## 🚀 Installation & Setup

Follow these steps to run the application on your local machine:

### 1. Clone the Repository
Clone the repository or download the source code:
```bash
git clone https://github.com/YOUR_USERNAME/SCT_SD_1.git
cd SCT_SD_1
```

### 2. Install Dependencies
Install the required packages using pip:
```bash
pip install customtkinter pillow
```
*(If you have multiple Python versions, make sure to install them using your active environment's interpreter, e.g. `python -m pip install customtkinter pillow`)*

### 3. Run the Application
Start the application using Python:
```bash
python task1.py
```

---

## 📂 Naming Convention (Skillcraft Technology)
* **Repository Name**: `SCT_SD_1` (Software Development - Task 1)
