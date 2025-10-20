def bubble_sort(lista:list)-> list:
    p = 0
    t = 0
    for j in range(len(lista)-1):
        for i in range(len(lista) -1 - j):
            p += 1
            print(f"{p}\r", end="")
            atual = lista[i]
            proximo = lista [i+1]

            if atual > proximo:
                t += 1
                lista[i], lista[i+1] = proximo, atual
    print(p, t)

exemplo = [3, 0, 1, 8, 7, 2, 5, 4, 6, 9]
bubble_sort(exemplo)
print(exemplo)