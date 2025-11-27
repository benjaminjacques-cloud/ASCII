# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires

def artdecode(L):
    s = ""
    for car, nb in L:
        s += car * nb
    return s


def artcode_i(s):
    if s == "":
        return []

    L = []
    current = s[0]
    count = 1

    for c in s[1:]:
        if c == current:
            count += 1
        else:
            L.append((current, count))
            current = c
            count = 1

    L.append((current, count))
    return L


def artcode_r(s): 

    # cas de base
    if s == "":
        return []

    # compter combien de fois s[0] apparaît au début
    car = s[0]
    count = 1
    i = 1

    while i < len(s) and s[i] == car:
        count += 1
        i += 1

    # appel récursif sur la suite
    return [(car, count)] + artcode_r(s[count:])


#### Fonction principale

def main():
    print("ITÉRATIF :", artcode_i('MMMMaaacXolloMM'))
    print("RÉCURSIF :", artcode_r('MMMMaaacXolloMM'))

    L = [('M', 4), ('a', 3), ('c', 1), ('X', 1), ('o', 1), ('l', 2), ('o', 1), ('M', 2)]
    print("DECODE :", artdecode(L))


if __name__ == "__main__":
    main()
