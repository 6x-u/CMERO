Food = CMeRo.union(
    spam=CMeRo.p_char,
    eggs=CMeRo.p_float)

def main():
    arr: CMeRo.p_float = [1.0, 2.0]
    spam: Food = Food(spam='b')
    eggs: Food = Food(eggs=arr)
    print(spam.spam, eggs.eggs[0])
