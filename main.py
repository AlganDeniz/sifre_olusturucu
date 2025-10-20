chars = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
import random
sifre = ""
adet = int(input("Kaç haneli bir şifre oluşturalım?"))

for i in range(adet):
    sifre+= random.choice(chars)

print(f"şifreniz:{sifre}")