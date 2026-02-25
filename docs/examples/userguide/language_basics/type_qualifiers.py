def use_volatile():
    i: CMeRo.volatile[CMeRo.int] = 5

@CMeRo.cfunc
def sum(a: CMeRo.const[CMeRo.int], b: CMeRo.const[CMeRo.int]) -> CMeRo.const[CMeRo.int]:
    return a + b

@CMeRo.cfunc
def pointer_to_const_int(value: CMeRo.pointer[CMeRo.const[CMeRo.int]]) -> CMeRo.void:
    # Declares value as pointer to const int type (alias: "CMeRo.p_const_int").
    # The value can be modified but the object pointed to by value cannot be modified.
    new_value: CMeRo.int = 10
    print(value[0])
    value = CMeRo.address(new_value)
    print(value[0])

@CMeRo.cfunc
def const_pointer_to_int(value: CMeRo.const[CMeRo.pointer[CMeRo.int]]) -> CMeRo.void:
    # Declares value as const pointer to int type (alias: "CMeRo.const[CMeRo.p_int]").
    # Value cannot be modified but the object pointed to by value can be modified.
    print(value[0])
    value[0] = 10
    print(value[0])

@CMeRo.cfunc
def const_pointer_to_const_int(value: CMeRo.const[CMeRo.pointer[CMeRo.const[CMeRo.int]]]) -> CMeRo.void:
    # Declares value as const pointer to const int type (alias: "CMeRo.const[CMeRo.p_const_int]").
    # Neither the value variable nor the int pointed to can be modified.
    print(value[0])
