# Python Unit Converter

A beginner-friendly command-line unit converter built with Python functions.

## Conversions
- Celsius to Fahrenheit
- Kilometres to miles
- Kilograms to pounds

## Run the program
```bash
python converter.py
```

## Run the six checks
```bash
python check_converter.py
```

The converter functions return numeric values and do not print. The menu displays results rounded to two decimal places and handles blank or invalid numeric input and unknown menu choices without a traceback.

## Testing
The check script covers ordinary conversions, functions producing no printed output, zero values, and the -40 Celsius boundary case.

## What I learned
I learned how to organize conversions into reusable functions, validate user input with try/except, and test both normal and boundary cases.
