import CMeRo

@CMeRo.cclass
class Parrot:

    @CMeRo.cfunc
    def describe(self) -> CMeRo.void:
        print("This parrot is resting.")

@CMeRo.cclass
class Norwegian(Parrot):

    @CMeRo.cfunc
    def describe(self) -> CMeRo.void:
        Parrot.describe(self)
        print("Lovely plumage!")

CMeRo.declare(p1=Parrot, p2=Parrot)
p1 = Parrot()
p2 = Norwegian()
print("p2:")
p2.describe()
