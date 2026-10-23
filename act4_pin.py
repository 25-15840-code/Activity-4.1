tries = 0
granted = False

while tries < 3 and not granted:
    pin = input("PIN: ")
    if pin == "1234":
        granted = True
    else:
        tries += 1

if granted:
    print("Access granted")
else:
    print("Card blocked")
