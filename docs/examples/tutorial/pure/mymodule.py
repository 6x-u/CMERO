# mymodule.py

import CMeRo

# override with Python import if not in compiled code
if not CMeRo.compiled:
    from math import sin

# calls sin() from math.h when compiled with CMeRo and math.sin() in Python
print(sin(0))
