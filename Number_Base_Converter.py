
# Number base converter

# Hex to Dec

n_hex = input("Enter the Hex number: ")

def Hex2Dec(n_hex):

    n_dec = int(n_hex, 16)

    return n_dec


convertion = Hex2Dec(n_hex)


print(f"The decimal number is: {convertion}")
