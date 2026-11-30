# Unit Converter

A small command-line program that converts between common units and prints
the result to 2 decimal places.

## Conversions supported

| Menu number | Conversion      |
|-------------|-----------------|
| 1           | km  → miles     |
| 2           | kg  → pounds    |
| 3           | °C  → °F        |

## Requirements

- Python 3 (any recent version)

## How to run

1. Open a terminal in the folder that contains `converter.py`.
2. Run:

   ```
   python converter.py
   ```

   (On some systems use `python3 converter.py`.)

3. Follow the prompts:
   - Choose a conversion by typing **1**, **2**, or **3**.
   - Enter the value you want to convert.

## Example

```
Unit Converter
1. km  -> miles
2. kg  -> pounds
3. C   -> F
Choose a conversion (1, 2 or 3): 1
Enter the value to convert: 10
10.00 km = 6.21 miles
```

## Notes

- If you type a menu number other than 1, 2, or 3, the program prints
  `Invalid choice. Please pick 1, 2 or 3.`
- Results are always shown to 2 decimal places.
