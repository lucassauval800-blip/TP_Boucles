#%%
compteur = 10
for i in range(10, -1, -1) :
    print(i)
print("Démarrage de la station")

#%%
nombre = int(input("Ecrivez un nombre : "))

for i in range(1, 11):
    resultat = nombre * i
    print(f"{nombre} x {i} = {resultat}")
# %%
somme = 0
entier = int(input("Ecrivez un nombre : "))
for i in range(1, entier + 1):
    somme += i
print(somme)
    
# %%
humidite = int(input("Ecrivez une humidité en pourcentage : "))

while 0 > humidite > 100 :