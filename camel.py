camel=input("camelCase:")
snakeCase=""
for _ in camel:
    if _==_.upper():
        snakeCase=snakeCase+"_"+_
    else:
        snakeCase=snakeCase+_
print("snake_case",snakeCase)