# -*- coding: utf-8 -*-
"""
Created on Wed May 13 01:02:19 2026

@author: anamp
"""
    
text = "HELLO WORLD"

print("/n AND with 127 ")
for ch in text:
    result = ord(ch)& 127
    print(ch, "->", result,"->", chr(result))
    
print ("/n XOR with 127")
for ch in text:
    result = ord(ch) ^ 127
    print(ch, "->", result, "->", chr(result))
