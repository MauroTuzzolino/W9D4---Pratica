# ===============================
# ESERCIZI PYTHON
# ===============================

# -----------------------------------
# 1. Stampare ogni carattere con while
# -----------------------------------

nome_scuola = "Epicode"

i = 0
while i < len(nome_scuola):
    print(nome_scuola[i])
    i += 1


# -----------------------------------
# 2. Numeri da 0 a 20 con while
# -----------------------------------

i = 0

while i <= 20:
    print(i)
    i += 1


# -----------------------------------
# 3. Prime 10 potenze di 2 con while
# -----------------------------------

i = 0

while i < 10:
    print(2 ** i)
    i += 1


# -----------------------------------
# 4. Prime N potenze di 2
# -----------------------------------

N = int(input("Inserisci N: "))

i = 0

while i < N:
    print(2 ** i)
    i += 1


# -----------------------------------
# 5. Potenze di 2 minori di 25000
# -----------------------------------

i = 0

while 2 ** i < 25000:
    print(2 ** i)
    i += 1


# -----------------------------------
# 6. Stringa abbreviata
# -----------------------------------

testo = input("Inserisci una stringa: ")

if len(testo) < 6:
    print(testo)
else:
    print(testo[:3] + "..." + testo[-3:])


# -----------------------------------
# 7. Fattori primi
# -----------------------------------

numero = int(input("Inserisci numero: "))
fattori = []
divisore = 2

while numero > 1:
    while numero % divisore == 0:
        fattori.append(divisore)
        numero = numero // divisore
    divisore += 1

print(fattori)


# -----------------------------------
# 8. Stampare caratteri con for
# -----------------------------------

nome_scuola = "Epicode"

for lettera in nome_scuola:
    print(lettera)


# -----------------------------------
# 9. Prime 10 potenze di 2 con for
# -----------------------------------

for i in range(10):
    print(2 ** i)


# -----------------------------------
# 10. Prime N potenze di K
# while
# -----------------------------------

K = int(input("Inserisci K: "))
N = int(input("Inserisci N: "))

lista = []
i = 0

while i < N:
    lista.append(K ** i)
    i += 1

print(lista)


# for

lista = []

for i in range(N):
    lista.append(K ** i)

print(lista)


# -----------------------------------
# 11. Media guadagni
# -----------------------------------

guadagni = [100, 90, 70, 40, 50, 80, 90, 120, 80, 20, 50, 50]

somma = 0

for valore in guadagni:
    somma += valore

media = somma / len(guadagni)

print("Media:", media)


# -----------------------------------
# 12. Contare lettere e/E
# -----------------------------------

parole = ["Albergo", "Sedia", "Borgo", "Petalo", "Eremo", "Belvedere",
          "Semestre", "Esteta", "Sosta", "Orpello", "Abete",
          "Orologio", "Cesta", "Ermellino"]

for parola in parole:
    conteggio = parola.lower().count("e")
    print(parola, "->", conteggio)


# -----------------------------------
# 13. Dizionario auto
# -----------------------------------

auto = {
    "Ada": "Punto",
    "Ben": "Multipla",
    "Charlie": "Golf",
    "Debbie": "107"
}

print(auto)
print(auto["Debbie"])


# -----------------------------------
# 14. Auto non Multipla
# -----------------------------------

dizionario_auto = {
    "Ada": "Punto",
    "Ben": "Multipla",
    "Charlie": "Golf",
    "Debbie": "107"
}

for macchina in dizionario_auto.values():
    if macchina != "Multipla":
        print(macchina)


# -----------------------------------
# 15. Aggiornare dizionario
# -----------------------------------

dizionario_auto = {
    "Ada": "Punto",
    "Ben": "Multipla",
    "Charlie": "Golf",
    "Debbie": "107",
    "Emily": "A1"
}

nuovi_proprietari = {
    "Ben": "Polo",
    "Fred": "Octavia",
    "Grace": "Yaris",
    "Hugh": "Clio"
}

dizionario_auto.update(nuovi_proprietari)

print(dizionario_auto)

# Ben è stato aggiornato da Multipla a Polo