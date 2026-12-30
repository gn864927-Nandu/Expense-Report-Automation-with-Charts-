# Expense Report Automation with Charts

## Project Description

This project automates monthly expense reports using Python. It reads expense information from a CSV file, calculates monthly spending and category-wise totals, and generates charts automatically.

## Technologies Used

- Python
- Pandas
- Matplotlib
- CSV

## Features

1. Reads expense data from CSV files.
2. Skips missing and negative amounts.
3. Calculates monthly spending.
4. Calculates category-wise spending.
5. Finds the top 3 largest expenses each month.
6. Generates bar charts and line charts.
7. Saves the expense summary automatically.
8. Accepts input filename through command-line arguments.

## Installation

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python expense_report.py expenses.csv
```

## Generated Files

- charts/category_totals.png
- charts/monthly_spending.png
- expense_summary.txt

## Output

The program displays monthly totals, category totals, top expenses and skipped row counts.

## Conclusion

This project helps automate expense tracking and makes monthly spending analysis easier through Python and data visualization.