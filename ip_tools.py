def is_valid_octet(octet):
    try:
        if int(octet) < 0 or int(octet) > 255:
            return False
        elif len(octet)>1 and octet.startswith("0"):
            return False
        else:
            return True
    except ValueError:
        return False

def is_valid_ip(ip):
    octets = ip.split(".")
    if len(octets) != 4:
        return False
    for octet in octets:
        if not is_valid_octet(octet):
            return False
    return True
    
if __name__ == "__main__":
    print(is_valid_ip("192.168.1.10"))   # True
    print(is_valid_ip("192.168.1.256"))  # False
    print(is_valid_ip("192.168.01.1"))   # False
    print(is_valid_ip("192.168.1"))      # False
    print(is_valid_ip("192.168.1."))     # False
    print(is_valid_ip("hola"))           # False

