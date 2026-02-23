
# 🧪 Selenium UI Tests (Python + Pytest)

## 📌 Project Description

This project contains automated UI tests for the Registration page using:

* Python
* Selenium WebDriver
* Pytest


# ⚙️ Requirements

Before running tests, make sure you have:

* Python 3.9+
* Google Chrome installed
* ChromeDriver matching your Chrome version

Check Python version:

python --version


# 📥 Installation

## 1️⃣ Clone or Download Project

git clone <repository_url>
cd selenium_tests

Or just open the project folder.



## 2️⃣ Create Virtual Environment (Recommended)

python -m venv venv

### Activate Virtual Environment

**Windows (PowerShell):**

.\venv\Scripts\activate

**Windows (CMD):**

venv\Scripts\activate

**Mac/Linux:**

source venv/bin/activate

You should see `(venv)` in terminal.


## 3️⃣ Install Dependencies

pip install -r requirements.txt


If no requirements file:

pip install selenium pytest



# 🌐 ChromeDriver Setup

1. Check your Chrome version:
   chrome://settings/help
   

2. Download matching ChromeDriver:
   [https://chromedriver.chromium.org/downloads](https://chromedriver.chromium.org/downloads)

3. Place `chromedriver.exe`:

   * inside project folder
     OR
   * add it to system PATH



# ▶️ Running Tests

From project root directory:

### Recommended way (works on all systems):

python -m pytest -v

Alternative (if pytest in PATH):

pytest -v


# 📊 Running Specific Test File

python -m pytest test_registration.py -v


# 🧪 Run Tests in Headless Mode (Optional)

Modify WebDriver setup:
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)


# 📁 Project Structure Example

selenium_tests/
│
├── test_registration.py
├── README.md


# ❗ Common Issues

### ❌ “pytest not recognized”

Run:

python -m pytest -v

### ❌ WebDriver error

Make sure:

* ChromeDriver version matches Chrome browser
* Driver is in PATH


# ✅ Expected Result

After running:

python -m pytest -v

You should see:


collected X items
test_registration.py::test_positive PASSED
test_registration.py::test_negative PASSED
