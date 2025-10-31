# Kirjuta programm, mis antud arvu n (1–9) põhjal kuvab ekraanile n loomakest. Kahe loomakese vahel on tühikurida (tühikute veerg).Lubatud on tühik pärast viimast loomakest.

n = int(input("küsi loomakeste arv 1-9: "))

kuju = """ ^---^
( o o )
 ! = !/)"""


for i in range(n):
    print(kuju)


#Väljasta naturaalarvude astmed, mis ei ületa arvu n×100. Kasutaja määrab astme näitaja ja arvu n.

k = int(input("sisesta astme näitaja k: "))
n = int(input("Sisesta arv n: "))
püür = n*100

i = 1
while True:
    lamp = i ** k
    if lamp > püür:
        break
    print(lamp)
    i += 1


# Antud on klassi õpilaste füüsika hinded.Leia minimaalne ja maksimaalne hinne (hinded ja õpilaste arv genereeritakse juhuslikult).

from random import * 

hinded = print(randint(1,5))

õpiliastearv = print(randint(15,30)) 

# Üherakuline amööb jaguneb iga 3 tunni järel kaheks rakuks. Määra, mitu rakku on 3, 6, 9, ..., 24 tunni pärast, kui alguses oli üks rakk.


Üherakulineamööb = 1
jagunemisaeg = 3
koguaeg = 24

for tund in range(jagunemisaeg, koguaeg + 1, jagunemisaeg):
    rakud = Üherakulineamööb * (2 * (tund / jagunemisaeg))
    print(f"{tund} tunni pärast: {rakud} rakku") 

#Käsna-Kalle praeb kotlette.Tal on K kotletti ja ühele pannile mahub M kotletti.Arvuta, mitu täis pannitäit tuleb praadida ja mitu kotletti jääb viimasele pannile.Kasuta ainult tsüklit ja lahutamist.


K = 42
M = 4

täispannid = 0

while K >= M:
    K = K - M
    täispannid += 1

viimaselepannile = K

print("Täispannitäid:", täispannid)
print("Kotletti viimasele pannile:", viimaselepannile)


