"""Run six simple checks for converter.py."""
from contextlib import redirect_stdout
from io import StringIO
import math

from converter import celsius_to_fahrenheit, km_to_miles, kg_to_pounds


def run_check(name, condition):
    print(f"{'PASS' if condition else 'FAIL'} - {name}")


# 1. Standard temperature conversion
run_check("100 C converts to 212 F", math.isclose(celsius_to_fahrenheit(100), 212))

# 2. Standard distance conversion
run_check("1 km converts to about 0.621371 miles", math.isclose(km_to_miles(1), 0.621371, rel_tol=1e-9))

# 3. Standard weight conversion
run_check("1 kg converts to about 2.20462 pounds", math.isclose(kg_to_pounds(1), 2.20462, rel_tol=1e-9))

# 4. Conversion functions return values without printing
buffer = StringIO()
with redirect_stdout(buffer):
    celsius_to_fahrenheit(25)
    km_to_miles(5)
    kg_to_pounds(3)
run_check("conversion functions print nothing", buffer.getvalue() == "")

# 5. Zero boundary cases
run_check("zero km and zero kg convert to zero", km_to_miles(0) == 0 and kg_to_pounds(0) == 0)

# 6. Negative temperature boundary case
run_check("minus 40 C converts to minus 40 F", math.isclose(celsius_to_fahrenheit(-40), -40))
