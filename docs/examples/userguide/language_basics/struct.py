Grail = CMeRo.struct(
    age=CMeRo.int,
    volume=CMeRo.float)

def main():
    grail: Grail = Grail(5, 3.0)
    print(grail.age, grail.volume)
