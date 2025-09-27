# Dice Fairness Checker

This is a simple yet powerful Python script to determine if a standard 6-sided die is fair or biased. It takes a sequence of dice rolls as input and performs a Chi-Squared Goodness-of-Fit test to calculate a p-value, which indicates the likelihood that the observed results came from a fair die.

## 📊 Core Concept

The script is based on a fundamental statistical method called the **Chi-Squared ($\chi^2$) Test**. In simple terms, it works like this:

1.  **Assume the die is fair** (this is the "null hypothesis").
2.  **Calculate the expected results** for a fair die (i.e., each side should appear an equal number of times).
3.  **Compare your actual results** to the expected results.
4.  The test produces a **p-value**, which is the probability of seeing your results (or something even more skewed) if the die was actually fair.
5.  A very small p-value (typically **< 0.05**) suggests your results are so unlikely that our initial assumption of a fair die is probably wrong.

---

## ⚙️ Setup and Installation (WSL)

Follow these steps carefully within your WSL terminal to set up the project environment.

### Prerequisites
* Windows Subsystem for Linux (WSL) installed.
* Python 3 installed in your WSL distribution.

### Step-by-Step Installation

1.  **Navigate to your project directory:**
    ```bash
    # Replace the path with the location of your project folder
    cd /mnt/c/2025AIDEV/L6
    ```

2.  **Create and Activate a Virtual Environment (Very Important!)**

    You may have encountered an `externally-managed-environment` error when trying to install Python packages. This is a safety feature in modern Linux. The correct way to install packages is inside a "virtual environment," which is a private sandbox for your project.

    ```bash
    # 1. Create the virtual environment folder (we'll call it 'venv')
    python3 -m venv venv

    # 2. Activate it (turn it on)
    source venv/bin/activate
    ```
    After activating, your terminal prompt will change to show `(venv)` at the beginning. This means the sandbox is active.

3.  **Install Required Libraries**

    With the virtual environment active, install the necessary libraries from the `requirements.txt` file.

    ```bash
    # This command reads the file and installs the specific libraries needed
    pip install -r requirements.txt
    ```

---

## 🚀 How to Run the Script

Make sure your virtual environment is active (`(venv)` should be in your prompt). If it's not, run `source venv/bin/activate` again.

1.  **Execute the Python script:**
    ```bash
    python3 check_dice.py
    ```

2.  **Enter your data:**
    The script will prompt you to enter your dice rolls. Type them in, separated by spaces, and press Enter.

    **Example Interaction:**
    ```
    --- Dice Fairness Checker ---
    Enter your dice rolls, separated by spaces (e.g., 1 2 2 2 2): 1 2 2 2 2

    Analyzing 5 rolls...

    WARNING: The number of rolls is very small.
    The statistical test may not be reliable with so little data.
    For best results, you should have at least 30 rolls.

    --- Results ---
    Observed Counts (1, 2, 3, 4, 5, 6): [1, 4, 0, 0, 0, 0]
    Chi-Squared Statistic: 15.4000
    P-value: 0.0088

    --- Conclusion ---
    Since the p-value (0.0088) is LESS than 0.05, the result is statistically significant.
    Conclusion: You have strong evidence that the die is NOT working properly (biased).
    ```

---

## 📦 Updating Your GitHub Repository

Use these commands within your WSL terminal to save your project to your GitHub account.

### One-Time Setup (For a New Project)

First, go to [GitHub.com](https://github.com) and create a new, empty repository. Let's say you name it `dice-checker`. After creating it, GitHub will give you a repository URL. It will look like this: `https://github.com/YourUsername/dice-checker.git`.

1.  **Initialize Git in your folder:**
    ```bash
    git init
    ```

2.  **Connect your local folder to your remote GitHub repository:**
    ```bash
    # Make sure to replace the URL with your own repository's URL
    git remote add origin [https://github.com/YourUsername/dice-checker.git](https://github.com/YourUsername/dice-checker.git)
    ```

3.  **Switch to the `main` branch (modern standard):**
    ```bash
    git branch -M main
    ```

### The Regular Workflow (Every Time You Change Code)

Follow these three steps to upload your changes.

1.  **Step 1: Stage Your Changes**

    This tells Git which files you want to save.

    ```bash
    # Stage all new and modified files in the current folder
    git add .
    ```
    *Layman's Explanation: You're putting all your changed files into a "box" to get them ready for shipping to GitHub.*

2.  **Step 2: Commit Your Changes**

    This saves a snapshot of your staged files. You must include a message describing the change.

    ```bash
    # The -m flag is for the message. Be descriptive!
    git commit -m "Add thorough README.md and setup instructions"
    ```
    *Layman's Explanation: You're putting a descriptive label on the "box," explaining what's inside (e.g., "Created the first version of the script").*

3.  **Step 3: Push to GitHub**

    This uploads your committed changes to your online GitHub repository.

    ```bash
    git push -u origin main
    ```
    *Layman's Explanation: You're "shipping the box" to the GitHub servers, making your work public and safely backed up.*
    *(Note: After the very first push, you can usually just use `git push`)*
