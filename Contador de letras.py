Soma=0
frase=input("Mete aqui a tua frase")
letra=input("Mete aqui a letra que desejas contar")
for x in frase:
    if x==letra:
        Soma+=1
print(f"A letra{letra} aparece {Soma} vezes")