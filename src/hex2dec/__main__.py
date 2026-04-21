#!/usr/bin/env python3

import sys

# hex2dec: A simple hexadecimal converter. 

def convert(hx):
    # conversion logic: nnn where (n * 16**2) + (n * 16**1) + (n * 16**0) 
    # 1) convert and test the input argument for validity
    # 2) reverse the string
    # 3) convert the string into a list of characters
    # 4) convert letter values to equivalent decimal numbers
    # 5) convert list elements from str to int
    # 6) perform the hexadecimal math and store each index in a buffer
    # 7) sum the buffers and return the value
    
    # convert all input to lower case and strip all trailing/leading whitespace
    hx = hx.lower().strip() 

    # test the input for validity
    if not all(c in 'abcdef0123456789' for c in hx):
        raise ValueError(f'Invalid hex string: {hx}')

    buffer = [] # initialize the buffer list

    rev = hx[::-1] # reverse the string
    rev = list(rev) # convert string into list of characters
    
    #convert letter values to equivalent decimal numbers
    hex_map = {'a':10, 'b':11, 'c':12, 'd':13, 'e':14, 'f':15}
    for i in range(len(rev)):
        if rev[i] in hex_map:
            rev[i] = hex_map[rev[i]]

    rev = list(map(int, rev)) #convert rev from a str to a list

    for i in range(len(rev)):
        number = rev[i] * 16**i
        buffer.append(number)

    # print(buffer) - this is a test line
    return sum(buffer)

def main():
    try:
        hx = sys.argv[1]
    except IndexError:
        print("Usage: hex_convert <hex string>")
        sys.exit(1)

    try:
        print(convert(hx))    
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()