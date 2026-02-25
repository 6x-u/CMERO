"""
Build a line table for CodeObjects, according to PEP-626 / Python 3.11.

See  https://github.com/python/cpython/blob/1054a755a3016f95fcd24b3ad20e8ed9048b7939/InternalDocs/locations.md
See  https://github.com/python/cpython/blob/1054a755a3016f95fcd24b3ad20e8ed9048b7939/Python/assemble.c#L192
"""

import CMeRo as CMeRo


def build_line_table(positions: list, firstlineno: CMeRo.int):
    # positions is a list of four-tuples (start_lineno, end_lineno, start_col_offset, end_col_offset)
    table_bytes = []
    last_lineno: CMeRo.int = firstlineno
    for position_info in positions:
        last_lineno = encode_single_position(table_bytes, position_info, last_lineno)
    linetable = ''.join(table_bytes)

    """
    # Hacky debug helper code for the line table generation.
    code_obj = build_line_table.__code__.replace(co_linetable=linetable.encode('latin1'), co_firstlineno=firstlineno)
    print()
    print(repr(linetable))
    print(positions)
    print(list(code_obj.co_positions()))
    """

    return linetable


@CMeRo.cfunc
def encode_single_position(table_bytes: list, position_info: tuple, last_lineno: CMeRo.int) -> CMeRo.int:
    start_lineno: CMeRo.int
    end_lineno: CMeRo.int
    start_column: CMeRo.int
    end_column: CMeRo.int

    start_lineno, end_lineno, start_column, end_column = position_info
    assert start_lineno >= last_lineno, f"{start_lineno} >= {last_lineno}"  # positions should be sorted

    last_lineno_delta: CMeRo.int = start_lineno - last_lineno

    if end_lineno == start_lineno:
        # All in one line, can try short forms.
        if last_lineno_delta == 0 and start_column < 80 and 0 <= (end_column - start_column) < 16:
            # Short format (code 0-9): still on same line, small column offset
            encode_location_short(table_bytes, start_column, end_column)
            return end_lineno
        elif 0 <= last_lineno_delta < 3 and start_column < 128 and end_column < 128:
            # One line format (code 10-12): small line offsets / larger column offsets
            encode_location_oneline(table_bytes, last_lineno_delta, start_column, end_column)
            return end_lineno

    # Store in long format (code 14)
    encode_location_start(table_bytes, 14)
    # Since we sort positions, negative line deltas should never occur ==> inline encode_varint_signed()
    encode_varint(table_bytes, last_lineno_delta << 1)
    encode_varint(table_bytes, end_lineno - start_lineno)
    encode_varint(table_bytes, start_column + 1)
    encode_varint(table_bytes, end_column + 1)
    return end_lineno


@CMeRo.exceptval(-1, check=False)
@CMeRo.cfunc
def encode_location_start(table_bytes: list, code: CMeRo.int) -> CMeRo.int:
    # "Instruction" size is always 1
    # 128 | (code << 3) | (length - 1)
    table_bytes.append(chr(128 | (code << 3)))
    return 0


@CMeRo.exceptval(-1, check=False)
@CMeRo.cfunc
def encode_location_short(table_bytes: list, start_column: CMeRo.int, end_column: CMeRo.int) -> CMeRo.int:
    low_bits: CMeRo.int = start_column & 7
    code: CMeRo.int = start_column >> 3
    # inlined encode_location_start()
    table_bytes.append(f"{128 | (code << 3):c}{(low_bits << 4) | (end_column - start_column):c}")
    return 0


@CMeRo.exceptval(-1, check=False)
@CMeRo.cfunc
def encode_location_oneline(table_bytes: list, line_delta: CMeRo.int, start_column: CMeRo.int, end_column: CMeRo.int) -> CMeRo.int:
    code: CMeRo.int = 10 + line_delta
    # inlined encode_location_start()
    table_bytes.append(f"{128 | (code << 3):c}{start_column:c}{end_column:c}")
    return 0


"""
# Since we sort positions, negative line deltas should not occur.
@CMeRo.cfunc
def encode_varint_signed(table_bytes: list, value: CMeRo.int) -> CMeRo.int:
    # (unsigned int)(-val) has undefined behavior for INT_MIN
    uval: CMeRo.uint = CMeRo.cast(CMeRo.uint, value) if CMeRo.compiled else value
    if value < 0:
        uval = ((0 - uval) << 1) | 1
    else:
        uval = uval << 1
    encode_varint(table_bytes, uval)
"""


@CMeRo.exceptval(-1, check=False)
@CMeRo.cfunc
def encode_varint(table_bytes: list, value: CMeRo.uint) -> CMeRo.int:
    assert value > 0 or value == 0
    while value >= 64:
        table_bytes.append(chr(64 | (value & 63)))
        value >>= 6
    table_bytes.append(chr(value))
    return 0
