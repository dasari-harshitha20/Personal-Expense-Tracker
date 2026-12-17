# Personal Expense Tracker with CSV

## Project Description

The Personal Expense Tracker is a beginner-friendly Python application
for recording and managing daily expenses by category.

It stores expense details in a CSV file so that records remain available
after the program is closed and restarted.

## Features

-   Add a new expense.
-   View all recorded expenses.
-   Filter expenses by category.
-   Filter expenses by month.
-   Calculate total spending for each category.
-   Display the grand total of all expenses.
-   Identify the biggest single expense.
-   Validate dates and amounts.

## Technologies Used

-   Python 3.10 or newer
-   `csv` module
-   `os` module
-   `datetime` module

## Project Files

-   `expense_tracker.py` --- main Python program.
-   `expenses.csv` --- stores expense records.
-   `README.md` --- project documentation.

## How to Run

1.  Install Python 3.10 or newer.

2.  Open the `Project03` folder in Visual Studio Code.

3.  Open the integrated terminal.

4.  Run:

    ``` bash
    python expense_tracker.py
    ```

5.  Choose an option from the menu and follow the prompts.

The program creates `expenses.csv` automatically if it does not already
exist.

## CSV Format

The CSV file uses these columns:

`date,category,description,amount`

Example records:

``` csv
date,category,description,amount
2026-11-01,Food,Breakfast,80
2026-11-02,Travel,Bus,50
2026-12-03,Bills,Mobile Recharge,299
```

## Input Format

-   Date: `YYYY-MM-DD`
-   Amount: a non-negative number
-   Category and description: text entered by the user

## Menu Options

1.  Add Expense
2.  View All Expenses
3.  Filter Expenses
4.  Expense Summary
5.  Quit

## Testing

Test the application with at least ten sample expenses across two
different months. After entering the records, quit and restart the
program to confirm that the data remains in `expenses.csv`.

Use made-up sample data only. Do not include real bank details or other
sensitive financial information.

## Expected Learning Outcomes

This project demonstrates: - Reading and writing CSV files. - Validating
dates and amounts. - Grouping and totaling data by category. - Building
a simple menu-driven Python program. - Persisting structured data
between program runs.
