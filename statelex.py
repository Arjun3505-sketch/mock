def is_identifier(s):
    if not (s[0].isalpha() or s[0] == '_'):
        return False

    for ch in s[1:]:
        if not (ch.isalnum() or ch == "_"):
            return False

    return True


word = input("Enter expression: ")

if word.isdigit():
    print("<INTEGER>", word)

elif word in ['int', 'switch', 'if', 'else']:
    print("<KEYWORD>", word)

elif is_identifier(word):
    print("<ID>", word)

else:
    print("INVALID ID")