# breaking Vigenere from the command line

from findKeyLength import getPossibleKeyLengths
from findKeyWord import getPossibleKeys
from vigenere_functions import *
import sys

def main():
    cipher_filename = sys.argv[1]
    cipher_filename = 'ciphertexts/' + cipher_filename
    with open(cipher_filename, 'r') as inp:
        ctext = inp.read()
    ctext=ctext.lower()
    possible_lengths = getPossibleKeyLengths(ctext)
    possible_keys = getPossibleKeys(ctext, possible_lengths)
    print('possible keys: ',possible_keys)
    for key in possible_keys:
        print(f'{key}:')
        print(vigenere_decrypt(ctext, key))


if __name__ == '__main__':
    main()
