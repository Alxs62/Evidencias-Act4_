#secuencia de cuadrados
Num=int(input("numero positivo:"))
i=1
while True:
    print(i**2, end=" ")
    i+=1
    if i > Num:
        break
print("secuencia de cuadrados hasta:",Num)