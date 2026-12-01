# Spending Tracker

This is my Data Centric Programming assignment for 2026. I made a Python app to record and explore my spending using receipts.


## Questions

These are the questions I wanted to answer with my data:

1. Which shops do I spend the most money in?
2. How much do I spend on Food compared with Household items?
3. How does my spending change from one purchase date to another?

## Data Dictionary

Each row in my CSV is one item line from a receipt. The columns must stay in this order because my Python code checks the CSV header.

| Column | Type | Unit / format | How I record it |
|---|---|---|---|
| `date` | Date | `YYYY-MM-DD` | The date printed on the receipt or shown on the Amazon order page |
| `category` | Category | `Food` or `Household` | The type of item I bought |
| `item` | Text | Receipt item name | The item description from the receipt |
| `quantity` | Integer | Number of units | The quantity shown for that item line |
| `amount` | Number | Euros | The total I paid for that item line, including its quantity and any discounts |
| `shop` | Category | Shop name | `Lidl`, `Tesco`, `SuperValu`, `Dunnes`, `IKEA` or `Amazon` |
| `payment_method` | Category | `Cash`, `Card` or `Unknown` | How I paid, or `Unknown` if I cannot confirm it |

## About My Project

My app stores the CSV data in an SQLite database. I can use the menu in `main.py` to view, search, filter, add and delete purchases. I use `analysis.py` to analyse the data with pandas and create charts with Matplotlib.

The dataset currently has 85 purchase records from 3 September to 1 December 2026. Together, they contain 97 items.

## How to Run It

I need Python 3, pandas and Matplotlib. SQLite is included with Python.

To install the libraries, I run:

```bash
pip install pandas matplotlib
```

To start the menu, I run:

```bash
python main.py
```

When `main.py` starts, it checks `data/spendings.csv` and loads the records into `spending.db`. The CSV is the main data file. If the database or table does not exist, the app creates it. For date input, I can use `YYYY-MM-DD` or `YYYYMMDD`.

After running `main.py` and exiting the menu, I run this command to analyse the records stored in SQLite and create the charts:

```bash
python analysis.py
```

## How My Project Works

- `main.py` checks the dates, categories, shops, payment methods, quantities and amounts before loading purchases into SQLite.
- The menu lets me view, search, filter, add and delete purchases.
- `analysis.py` loads the SQLite table into a pandas DataFrame with an SQL query, prints statistics and saves charts in the `charts` folder.
- My charts show spending by shop, category, date and payment method.

## What I Found

My 85 records show total spending of **€472.45**. I recorded 97 items, and the average amount per record was **€5.56**.

- I spent the most at IKEA: **€232.00**. Lidl was next at **€118.04**, followed by Amazon at **€42.89** across three orders.
- I spent **€277.25** on Household items and **€195.20** on Food.
- My biggest spending day was **14 November**, when I spent **€246.04**. This was mainly because I bought furniture at IKEA, so it is a one-off high day rather than my usual spending.
- I paid **€428.44** by card and **€44.01** in cash.

These results only cover the purchases in my dataset. The IKEA furniture purchase has a big effect on the totals, and I do not have a purchase record for every day.

### Charts

![My spending by shop](charts/spending_by_shop.png)

![My spending by category](charts/spending_by_category.png)

![My daily spending](charts/daily_spending.png)

![My spending by payment method](charts/payment_methods.png)

## How I Collected the Data

I collected printed receipts. If I could not get a printed receipt or had lost one, I looked for the digital receipt instead. I found that Lidl Plus saves digital receipts when I scan the app at checkout. I used the receipts to enter the purchase date, item, quantity, amount, shop and payment method in my CSV.

I added receipt images to `data/receipts/` to help check the entries. The Amazon order pages show the product names, purchase dates and totals. The Lidl Plus screenshot shows where I find my digital receipts.

Using the receipts helped me check item names, quantities and prices. My data only has purchases on 35 different dates, so it does not show spending for every day. I cannot tell from the dataset whether a day without a row means I made no purchase or missed a receipt, so I only compare the days that have records.

This photo shows some of the paper receipts I used:

![Some of my paper receipts](data/receipts/all.jpg)

These are examples of my Amazon orders:

![Amazon order screenshot showing the item and total](data/receipts/IMG_1322.PNG)

![Amazon order screenshot showing another item and total](data/receipts/IMG_1323.PNG)

![Amazon order screenshot showing another item and total](data/receipts/IMG_1324.PNG)

This is where I find Digital Receipts in Lidl Plus:

![Lidl Plus screen where I open Digital Receipts](data/receipts/lidl.jpg)


## Files in My Project

| File or folder | What it contains |
|---|---|
| `main.py` | My interactive menu, data checks and SQLite code |
| `analysis.py` | My pandas analysis and Matplotlib charts |
| `data/spendings.csv` | My 85 receipt item records |
| `data/receipts/` | Receipt images I used to check the records |
| `spending.db` | The SQLite database created by my app |
| `charts/` | Charts created by `analysis.py` |

## References

- [Data Centric Programming 2026 assignment brief](https://github.com/skooter500/dcp26-assignment/blob/main/dataset_assignment.md)
- [Python dictionaries — W3Schools](https://www.w3schools.com/python/python_dictionaries.asp)
- [Use of `*args` and `**kwargs` — Stack Overflow](https://stackoverflow.com/questions/3394835/use-of-args-and-kwargs)
- [Python list comprehensions — W3Schools](https://www.w3schools.com/python/python_lists_comprehension.asp)

## What I Am Most Proud Of

Overall, I feel that this project helped me take my Python programming to the next level. I learned how to structure and use dictionaries and functions. I can use this way of thinking in other programming languages too, because understanding the process is more important than memorising syntax.

## What I Learned

This project improved my understanding of dictionaries and Python's `csv` library. Using them together was one of the hardest parts for me at first. Object-oriented programming was also confusing before I started, but I understand it much better now. I was missing receipts for some purchases, so I looked for another way to find the details. I found that the Lidl Plus app saves digital receipts when I scan it at checkout.
