# CMeRo: nonecheck=True
#        ^^^ Turns on nonecheck globally

import CMeRo

@CMeRo.cclass
class MyClass:
    pass

# Turn off nonecheck locally for the function
@CMeRo.nonecheck(False)
def func():
    obj: MyClass = None
    try:
        # Turn nonecheck on again for a block
        with CMeRo.nonecheck(True):
            print(obj.myfunc())  # Raises exception
    except AttributeError:
        pass
    print(obj.myfunc())  # Hope for a crash!
