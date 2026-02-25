from CMeRo.cimports.strstr import strstr

def main():
    data: CMeRo.p_char = "hfvcakdfagbcffvschvxcdfgccbcfhvgcsnfxjh"

    pos = strstr(needle='akd', haystack=data)
    print(pos is not CMeRo.NULL)
