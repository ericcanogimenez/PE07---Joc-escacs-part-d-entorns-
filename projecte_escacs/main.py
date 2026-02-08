import copy

tauler_inicial = [
    ["t", "c", "a", "q", "k", "a", "c", "t"],
    ["p", "p", "p", "p", "p", "p", "p", "p"],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    ["P", "P", "P", "P", "P", "P", "P", "P"],
    ["T", "C", "A", "K", "Q", "A", "C", "T"]
]

tauler = copy.deepcopy(tauler_inicial)
jugador_actual = None
nom_blanques = None
nom_negres = None
historial = [] 
menjades = []  

def dibuixar_tauler():
    print("\n    A B C D E F G H")
    print("  -------------------")
    for i, fila in enumerate(tauler):
        print(str(i+1) + " |", end=" ")
        for casella in fila:
            print(casella, end=" ")
        print("| " + str(i+1))
    print("  -------------------")
    print("    A B C D E F G H\n")

def passar_a_numeros(pos):
    lletres = ["A","B","C","D","E","F","G","H"]
    col = lletres.index(pos[0].upper())
    fila = int(pos[1]) - 1
    return fila, col

def fer_moviment(f1, c1, f2, c2):
    peça = tauler[f1][c1]
    desti = tauler[f2][c2]
    
    if desti != ".":
        menjades.append(desti)
        print(f"BUM! T'has menjat una {desti}!")
    
    tauler[f2][c2] = peça
    tauler[f1][c1] = "."
    
    historial.append(f"{jugador_actual} ha mogut {peça} de {f1+1},{c1} a {f2+1},{c2}")


def mov_peo(f1, c1, f2, c2):
    peça = tauler[f1][c1]
    if peça == "P":
        if c1 == c2 and f2 == f1 - 1 and tauler[f2][c2] == ".":
            return True
        if abs(c1 - c2) == 1 and f2 == f1 - 1 and tauler[f2][c2].islower():
            return True
    elif peça == "p":
        if c1 == c2 and f2 == f1 + 1 and tauler[f2][c2] == ".":
            return True
        if abs(c1 - c2) == 1 and f2 == f1 + 1 and tauler[f2][c2].isupper():
            return True
    return False

def mov_cavall(f1, c1, f2, c2):
    df = abs(f2 - f1)
    dc = abs(c2 - c1)
    if (df == 2 and dc == 1) or (df == 1 and dc == 2):
        desti = tauler[f2][c2]
        peça = tauler[f1][c1]
        if peça.isupper() and (desti == "." or desti.islower()): return True
        if peça.islower() and (desti == "." or desti.isupper()): return True
    return False

def mov_torre(f1, c1, f2, c2):
    if f1 == f2 or c1 == c2:
        pas_f = 1 if f2 > f1 else -1 if f2 < f1 else 0
        pas_c = 1 if c2 > c1 else -1 if c2 < c1 else 0
        curr_f, curr_c = f1 + pas_f, c1 + pas_c
        while curr_f != f2 or curr_c != c2:
            if tauler[curr_f][curr_c] != ".": return False
            curr_f += pas_f
            curr_c += pas_c
        desti = tauler[f2][c2]
        peça = tauler[f1][c1]
        if peça.isupper() and (desti == "." or desti.islower()): return True
        if peça.islower() and (desti == "." or desti.isupper()): return True
    return False

def mov_alfil(f1, c1, f2, c2):
    if abs(f2 - f1) == abs(c2 - c1):
        pas_f = 1 if f2 > f1 else -1
        pas_c = 1 if c2 > c1 else -1
        curr_f, curr_c = f1 + pas_f, c1 + pas_c
        while curr_f != f2:
            if tauler[curr_f][curr_c] != ".": return False
            curr_f += pas_f
            curr_c += pas_c
        desti = tauler[f2][c2]
        peça = tauler[f1][c1]
        if peça.isupper() and (desti == "." or desti.islower()): return True
        if peça.islower() and (desti == "." or desti.isupper()): return True
    return False

def mov_reina(f1, c1, f2, c2):
    return mov_torre(f1, c1, f2, c2) or mov_alfil(f1, c1, f2, c2)

def mov_rei(f1, c1, f2, c2):
    if abs(f2 - f1) <= 1 and abs(c2 - c1) <= 1:
        desti = tauler[f2][c2]
        peça = tauler[f1][c1]
        if peça.isupper() and (desti == "." or desti.islower()): return True
        if peça.islower() and (desti == "." or desti.isupper()): return True
    return False


def final_partida(qui_guanya):
    print("\n--- JOC ACABAT ---")
    print(f"El guanyador es: {qui_guanya}!")
    print("\nResum de moviments:")
    for m in historial:
        print("- " + m)
    print(f"\nPeces eliminades durant el joc: {menjades}")
    
    vols = input("\nVols tornar a jugar? (si/no): ").lower()
    if vols == "si":
        global tauler, historial, menjades, jugador_actual
        tauler = copy.deepcopy(tauler_inicial)
        historial = []
        menjades = []
        print(f"D'acord! Comença {qui_guanya} amb blanques.")
        jugador_actual = qui_guanya
        jugar()
    else:
        print("Adéu!")
        exit()


def jugar():
    global jugador_actual
    while True:
        dibuixar_tauler()
        print(f"Torn de {jugador_actual}")
        entrada = input("Digues el moviment (ex: A2 A3) o 'Abandonar': ")
        
        if entrada.upper() == "ABANDONAR":
            guanya = nom_negres if jugador_actual == nom_blanques else nom_blanques
            final_partida(guanya)
            break
            
        try:
            p1, p2 = entrada.split()
            f1, c1 = passar_a_numeros(p1)
            f2, c2 = passar_a_numeros(p2)
            
            peça = tauler[f1][c1]
            
            if (jugador_actual == nom_blanques and not peça.isupper()) or \
               (jugador_actual == nom_negres and not peça.islower()):
                print("Error: Aquesta peça no es teva!")
                continue
                
            ok = False
            tipus = peça.upper()
            if tipus == "P": ok = mov_peo(f1, c1, f2, c2)
            elif tipus == "C": ok = mov_cavall(f1, c1, f2, c2)
            elif tipus == "T": ok = mov_torre(f1, c1, f2, c2)
            elif tipus == "A": ok = mov_alfil(f1, c1, f2, c2)
            elif tipus == "Q": ok = mov_reina(f1, c1, f2, c2)
            elif tipus == "K": ok = mov_rei(f1, c1, f2, c2)
            
            if ok:
                fer_moviment(f1, c1, f2, c2)
                jugador_actual = nom_negres if jugador_actual == nom_blanques else nom_blanques
            else:
                print("Aquest moviment no es valid per aquesta peça!")
                
        except:
            print("Entrada incorrecta! Recorda fer servir el format A2 A3.")

def demanar_nom(msg):
    while True:
        n = input(msg)
        if n == "" or n.isdigit():
            print("El nom no pot estar buit ni ser un numero!")
        else:
            return n

def inici():
    global nom_blanques, nom_negres, jugador_actual
    print("BENVINGUTS ALS ESCACS")
    nom_blanques = demanar_nom("Nom jugador blanques: ")
    nom_negres = demanar_nom("Nom jugador negres: ")
    jugador_actual = nom_blanques
    jugar()

if __name__ == "__main__":
    inici()
