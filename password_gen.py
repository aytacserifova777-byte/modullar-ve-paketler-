def generate_password(length=12):
    if length < 8:
        try:
            raise ValueError("sifre en azi 8 simvol olmalidi ")
        except ValueError as error:
            print( error)
    import random 
    print( random.choice ("ABCDEFGHIJKLMNOPQRSTUVWXYZ"))
    import string 
    print(string.ascii_letters)
    print(string.ascii_lowercase)
    print(string.digits)
    print(string.punctuation)
    try:
        raise ValueError("sifre en azi 8 simvol olmalidi ")
    except ValueError as error:
        print( error)