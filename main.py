import random
import time

Notas = ["do", "re", "mi", "fa", "sol", "la", "si"]
cuerdas = [1, 2, 3, 4, 5, 6]

prev_nota = None

while True:
    nota = random.choice(Notas)
    if nota == prev_nota:
        # volver a elegir hasta que cambie (simple y eficiente con lista pequeña)
        while nota == prev_nota:
            nota = random.choice(Notas)
    cuerda = random.choice(cuerdas)
    print(f"Nota: {nota}  -  Cuerda: {cuerda}")
    prev_nota, prev_cuerda = nota, cuerda
    time.sleep(10)