"""Week 2: decode the GraphViz Online link into plain DOT source.

The puzzle's "GraphViz link" stores the whole graph inside the URL, compressed
with lz-string (compressToEncodedURIComponent). This script reverses that
without any network access.

Usage:
    python decode_graph.py "<full GraphViz link>" > ../data/graph.dot
"""
import sys
import urllib.parse as up

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+-$"


def lz_decompress(length, reset_value, get_next_value):
    dictionary = {0: 0, 1: 1, 2: 2}
    enlarge_in, dict_size, num_bits = 4, 4, 3
    result = []
    data_val, data_position, data_index = get_next_value(0), reset_value, 1

    def read_bits(n):
        nonlocal data_val, data_position, data_index
        bits, power = 0, 1
        while power != 2 ** n:
            resb = data_val & data_position
            data_position >>= 1
            if data_position == 0:
                data_position = reset_value
                data_val = get_next_value(data_index)
                data_index += 1
            bits |= (1 if resb > 0 else 0) * power
            power <<= 1
        return bits

    first = read_bits(2)
    if first == 0:
        c = chr(read_bits(8))
    elif first == 1:
        c = chr(read_bits(16))
    else:
        return ""
    dictionary[3] = c
    w = c
    result.append(c)
    while True:
        if data_index > length:
            return ""
        cc = read_bits(num_bits)
        if cc == 0:
            dictionary[dict_size] = chr(read_bits(8))
            dict_size += 1
            cc = dict_size - 1
            enlarge_in -= 1
        elif cc == 1:
            dictionary[dict_size] = chr(read_bits(16))
            dict_size += 1
            cc = dict_size - 1
            enlarge_in -= 1
        elif cc == 2:
            return "".join(result)
        if enlarge_in == 0:
            enlarge_in = 2 ** num_bits
            num_bits += 1
        if cc in dictionary:
            entry = dictionary[cc]
        elif cc == dict_size:
            entry = w + w[0]
        else:
            raise ValueError("bad compressed data")
        result.append(entry)
        dictionary[dict_size] = w + entry[0]
        dict_size += 1
        enlarge_in -= 1
        w = entry
        if enlarge_in == 0:
            enlarge_in = 2 ** num_bits
            num_bits += 1


def decode_url(url):
    query = up.urlparse(url).query
    compressed = up.parse_qs(query, keep_blank_values=True)["compressed"][0]
    compressed = compressed.replace(" ", "+")  # '+' is part of the lz alphabet
    return lz_decompress(len(compressed), 32, lambda i: ALPHABET.index(compressed[i]))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(decode_url(sys.argv[1]))
