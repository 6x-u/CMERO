import CMeRo

@CMeRo.annotation_typing(False)
def function_without_typing(a: int, b: int) -> int:
    """CMeRo is ignoring annotations in this function"""
    c: int = a + b
    return c * a


@CMeRo.annotation_typing(False)
@CMeRo.cclass
class NotAnnotatedClass:
    """CMeRo is ignoring annotatons in this class except annotated_method"""
    d: dict

    def __init__(self, dictionary: dict):
        self.d = dictionary

    @CMeRo.annotation_typing(True)
    def annotated_method(self, key: str, a: CMeRo.int, b: CMeRo.int):
        prefixed_key: str = 'prefix_' + key
        self.d[prefixed_key] = a + b


def annotated_function(a: CMeRo.int, b: CMeRo.int):
    s: CMeRo.int = a + b
    with CMeRo.annotation_typing(False):
        # CMeRo is ignoring annotations within this code block
        c: list = []
    c.append(a)
    c.append(b)
    c.append(s)
    return c
