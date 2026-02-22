sh=[".", "?", "!", ",", ";", ":", "—", "-", "...", "\"", "'", "(", ")", "[", "]", "{", "}", "<", ">", "/", "\\", "_", "@", "#", "$", "%", "&", "*", "^", "~", "|", " "]
digit=["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    ...
    b=True
    a=True
    count=0
    for _ in s:
        if _ in digit:
            count+=1

    if len(s)==6 and count<=4 and s[0] not in digit:
        i=-1
        for _ in s:
            i+=1
            if _ in digit:
                break
        for j in range(i,len(s)):
            if s[j] in digit:
                b=False
        
        for _ in s:
            if _ in sh:
                a=False
        if a and b:
            return True
                

        
        


main()