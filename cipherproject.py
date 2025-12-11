#Letters = 0
#
#O = input("Do you wish to cipher or de-cipher?").lower()
#if O == "ciper":
#    Msg = input("Enter a message")
#    Scale = input("How many letters do you wish to push forward")
#    Letters = Letters + Scale
#    print("Code Ciphered")
#    print(Msg)
#    print("To de-cipher your code, your Key is", Scale)
#elif O == "de-cipher":
#    Msg = input("Enter your code")
#    Scale = input("Enter your Key")
#    Letters = Letters - Scale
#    print("Code De-ciphered")
#    print(Msg)
#else:
#    while True:
#        print("Select one of the two options")
#        O = input("")

#Rough scale version


a = 1
b = 2
c = 3
d = 4
e = 5
f = 6
g = 7
h = 8
i = 9
j = 10
k = 11
l = 12
m = 13
n = 14
o = 15
p = 16
q = 17
r = 18
s = 19
t = 20
u = 21
v = 22
w = 23
x = 24
y = 25
z = 26

#Msg = input("Enter a message")
#key = int(input("Enter a key"))

#letter = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]


#for letter in Msg:
#    letter = letter =+ key # <----- Overcome this issue
#
#for letter in Msg:
#    print(Msg)

ciphertext = ""

O = input("Do you wish to cipher or de-cipher?").lower()
if O == "cipher":
    plaintext = input("Enter message you want encrypting:")
    shiftnum = int(input("Enter a key"))
    for letter in plaintext:
        asciiCode = ord(letter) + shiftnum
        if asciiCode > 122:
            asciiCode -= 26
        shiftedLetter = chr(asciiCode)
        ciphertext = ciphertext + shiftedLetter
    print(ciphertext)
elif O == "de-cipher":
    plaintext2 = input("Enter message you want de-ciphering:")
    shiftnum = int(input("Enter your message key"))
    for letter in plaintext2:
        asciiCode = ord(letter) - shiftnum
        if asciiCode > 122:
            asciiCode -= 26
        shiftedLetter = chr(asciiCode)
        ciphertext = ciphertext + shiftedLetter
    print(ciphertext)
