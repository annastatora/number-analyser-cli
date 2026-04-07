# 🔢 Number Analyzer CLI App

A Python command-line application that analyzes a list of numbers and provides detailed insights including even/odd classification, sums, averages, and min/max values — with built-in error handling.

---

## 🚀 Features

* ✅ Separate numbers into **even** and **odd**
* ➕ Calculate the **sum of even numbers**
* 📊 Calculate the **average of even numbers**
* 🔝 Find the **largest even number**
* 🔽 Find the **smallest even number**
* 🔁 Continuous input loop (analyze multiple inputs)
* ⚠️ **Error handling** for invalid user input

---

## 🛠️ Technologies Used

* Python 3
* Standard Library (no external dependencies)

---

## 📦 How to Run

1. Clone the repository:

```bash
git clone https://github.com/annastatora/number-analyzer-cli.git
cd number-analyzer-cli
```

2. Run the program:

```bash
python number_analyser.py
```

---

## 💡 Usage

Enter numbers separated by commas:

```
Enter numbers separated by commas: 1, 2, 3, 4, 10
```

---

## 📤 Example Output

```python
{
  'evens': [2, 4, 10],
  'odds': [1, 3],
  'sum_evens': 16,
  'average_even': 5.33,
  'largest_even': 10,
  'smallest_even': 2
}
```

---

## ⚠️ Error Handling

* Handles non-numeric input using `try/except`
* Prevents crashes from invalid entries
* Prompts user to re-enter valid data

Example:

```
Enter numbers separated by commas: 1, two, 3
Invalid input. Please enter only numbers.
```

---

## 📈 Future Improvements

* Add unit tests
* Add command-line arguments (argparse)
* Export results to file (CSV/JSON)
* Build a GUI or web version

---

## 🧠 What I Learned

* Input parsing and validation
* Exception handling (`try/except`)
* Working with lists and conditionals
* Writing reusable functions
* Structuring a CLI application
* Using Git & GitHub for version control

---

## 📄 License

This project is licensed under the MIT License.

---

## 👤 Author

Anna Todorova
GitHub: https://github.com/annastatora
