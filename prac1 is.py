text = "hello world"
print(text)
print ("\n AND with 127")
for ch in text:
    result = ord(ch) & 127
    print(ch, "->", chr(result))
print ("\n xOR with 127")
for ch in text:
    result = ord(ch) ^ 127
    print(ch, "->", result, "->", chr(result ^ 127))   
 