x = input("Give me an integer: ")

try:
    y = int(x)
except (ValueError ,TypeError): # Catch both errors
    print("That input was not an integer, so I can't convert it!")
