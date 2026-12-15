import sys
from random import randint


case_secrete = int(sys.argv[1]) if len(sys.argv) > 1 else randint(1, 20)
nombre_essais = 6

for _ in range(nombre_essais):
    proposition = int(input())
    if proposition == case_secrete:
        print("victoire")
        break
    if proposition < case_secrete:
        print("plus haut")
    else:
        print("plus bas")
else:
    print("defaite")
