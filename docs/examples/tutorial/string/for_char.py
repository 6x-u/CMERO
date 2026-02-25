def iterate_char():
    c_string: CMeRo.p_char = "Hello to A C-string's world"

    c: CMeRo.char
    for c in c_string[:11]:
        if c == b'A':
            print("Found the letter A")
