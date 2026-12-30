i=1
valid = True
ip_address = []

while (i<=4 and valid == True):
    octet_value = input(f"Please input your {i} octet:")
    try:
        if int(octet_value) < 0 or int(octet_value) > 255:
            print(f"Octet {int(octet_value)} is not valid (value should be between 0 and 255)")
            valid = False
        elif len(octet_value)>1 and octet_value.startswith("0"):
            print(f"Octet {int(octet_value)} is not valid two digit number cannot start with 0")
            valid = False
        else:
            ip_address.append(octet_value)
            i = i+1
    except ValueError:
        print("Value is not correct, should be a number between 0 and 255")
        valid = False

if valid == False:
    print(f"The IP address you provided is not correct, the {i} octet is incorrect. It should be a number between 0 and 255.")
else:
    result = ".".join(ip_address)
    print(f"The IP address you provided is: {result}")
