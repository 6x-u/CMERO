import CMeRo
try:
    import typing
    import dataclasses
except ImportError:
    pass  # The modules don't actually have to exists for CMeRo to use them as annotations

@dataclasses.dataclass
@CMeRo.cclass
class MyDataclass:
    # fields can be declared using annotations
    a: CMeRo.int = 0
    b: double = dataclasses.field(default_factory = lambda: 10, repr=False)


    c: str = 'hello'


    # typing.InitVar and typing.ClassVar also work
    d: dataclasses.InitVar[double] = 5
    e: typing.ClassVar[list] = []
