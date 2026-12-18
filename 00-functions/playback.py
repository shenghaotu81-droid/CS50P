put_in = input("Please input something: ")
put_out = ""
for char in put_in :
    if char.isspace():
        put_out += "..."
    else:
        put_out += char
print(put_out)
# print(put_in.replace(" ", "..."))
