**1. Setting Up Your Environment:**

* **Install Python:** If you haven’t already, you’ll need to download and install Python from the official website: [https://www.python.org/downloads/](https://www.python.org/downloads/)  Make sure to check the box during installation that adds Python to your PATH environment variable.
* **Text Editor:** You’ll need a text editor to write your code. Simple options include:
    * **Notepad (Windows):** It works, but it's not ideal.
    * **TextEdit (Mac):**  Similar to Notepad.
    * **VS Code (Visual Studio Code):** (Recommended - Free & Powerful): [https://code.visualstudio.com/](https://code.visualstudio.com/) – Install the Python extension for VS Code.
    * **Sublime Text:** Another popular option [https://www.sublimetext.com/](https://www.sublimetext.com/)

**2. Writing the Code:**

Open your text editor and type the following line of code:

```python
print("Hello, World!")
```

* **`print()`:** This is a built-in function in Python that displays output to the console (the terminal window where you run your program).
* **`"Hello, World!"`:**  This is a string – a sequence of characters enclosed in double quotes.  It's the text that you want to display.

**3. Saving the File:**

* **Save the file as `hello.py`:**  This is crucial! The `.py` extension tells the computer that it’s a Python file.  Make sure you save it in a location you can easily find.

**4. Running the Program:**

Now, open your terminal (Command Prompt on Windows, Terminal on Mac/Linux).  Navigate to the directory where you saved `hello.py`. You can do this by typing `cd` (change directory) followed by the path to your folder.

For example, if you saved it in a folder called "PythonProjects" on your desktop:

* **Windows:** `cd C:\Users\YourUsername\Desktop\PythonProjects`
* **Mac/Linux:** `cd /Users/YourUsername/Desktop/PythonProjects`

Once you’re in the correct directory, type the following command and press Enter:

```bash
python hello.py
```

**5. The Output:**

You should see the following output in your terminal:

```
Hello, World!
```

**Congratulations!** You've just run your first Python program.

**Explanation of What Happened:**

1.  The Python interpreter read the `hello.py` file.
2.  It found the `print()` function and the string `"Hello, World!"`.
3.  It executed the `print()` function, which caused the text to be displayed on your terminal.


**Next Steps:**

*   Experiment: Change the text inside the quotes to something else.  Save the file and run it again.
*   Learn about variables and basic data types (numbers, strings).

To help you further, here’s a simplified code example with explanation:

```python
# This is a comment.  Comments are ignored by the interpreter.
# They are useful for explaining your code.

greeting = "Hello, World!"  # Assign the string to a variable named 'greeting'
print(greeting)  # Print the value of the 'greeting' variable
```
