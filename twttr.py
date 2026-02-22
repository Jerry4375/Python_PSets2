vowel=["a","e","i","o","u","A","E","I","O","U"]

text=input("Input:")
omit=""
for _ in text:
    if _ not in vowel:
        omit=omit+_

print("Output:",omit)
