# -*- coding: utf-8 -*-
"""
Created on Sun Oct  6 16:17:05 2019
program: crypto.py
@author: Dani
"""
import math
import sys

num_letters = 26

def add_letters(a,b):
    if len(a)!= 1 or len(b)!= 1:
        return None
    if not a.isalpha() or not b.isalpha():
        return None
    return chr((ord(a.lower())+ord(b.lower())-2*ord('a'))%num_letters+ord('a'))

def add_strings(s,t):
    if not s.isalpha() or not t.isalpha():
        return None
    return ''.join([add_letters(s[i],t[i]) for i in range(min(len(s),len(t)))])

def vigenere_encrypt(s, k):
    t=k*math.ceil(len(s)/len(k))
    return add_strings(s,t)

def mod26_complement(s):
    return ''.join([chr((num_letters-(ord(s[i])-ord('a')))%num_letters+ord('a')) for i in range(len(s))])

def vigenere_decrypt(w, k):
    k=mod26_complement(k)
    t=k*math.ceil(len(w)/len(k))
    return add_strings(w,t)




    
    
    