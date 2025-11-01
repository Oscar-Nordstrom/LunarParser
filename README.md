# Lunar Parser

This is a tool to parse and visualize Lunar expenses

## Required

The tools required to run this tool

[Python 3.14](https://www.python.org/downloads/)

> If you did not install python from the link above you may need to install [pip](https://pip.pypa.io/en/stable/installation/) separately


#### Pandas

Linux
```bash
python -m pip install pandas
```
Windows
```bash
py -m pip install pandas
```

## Usage

Run the main.py file with an argument for the csv file you want to parse

```bash
python main.py /example/file.csv
```

Example output:

```
Expense per month:
Month
2025-04    5394.88
2025-05    6388.91
2025-06    2597.97
2025-07    6343.96
2025-08    6296.72
2025-09    3003.08
2025-10    5200.07
Freq: M, Name: Amount, dtype: float64
```