import time
import random
import copy
import heapq

# Gera tabuleiro 
def gerar_tabuleiro(n):
    return [[random.randint(0, 1) for _ in range(n)] for _ in range(n)]

# Verifica se todas as luzes estão ligadas
def objetivo(tab):
    return all(cell == 1 for row in tab for cell in row)

# Número de luzes apagadas
def heuristica(tab):
    return sum(cell == 0 for row in tab for cell in row)


def clicar(tab, i, j):
    n = len(tab)
    novo = copy.deepcopy(tab)

    for x, y in [(i,j), (i-1,j), (i+1,j), (i,j-1), (i,j+1)]:
        if 0 <= x < n and 0 <= y < n:
            novo[x][y] ^= 1

    return novo


def to_tuple(tab):
    return tuple(tuple(row) for row in tab)

# A*
def a_estrela(tab_inicial):
    fila = []
    visitados = set()

    heapq.heappush(fila, (heuristica(tab_inicial), 0, tab_inicial))

    while fila:
        f, g, atual = heapq.heappop(fila)

        if objetivo(atual):
            return g

        t = to_tuple(atual)
        if t in visitados:
            continue
        visitados.add(t)

        n = len(atual)

        for i in range(n):
            for j in range(n):
                novo = clicar(atual, i, j)
                t_novo = to_tuple(novo)

                if t_novo not in visitados:
                    g_novo = g + 1
                    f_novo = g_novo + heuristica(novo)
                    heapq.heappush(fila, (f_novo, g_novo, novo))

    return None

# -------- TESTE --------
if __name__ == "__main__":
    n = 5  # muda aqui para mudar tabela

    tabuleiro = gerar_tabuleiro(n)

    print("Tabuleiro inicial:")
    for linha in tabuleiro:
        print(linha)

    inicio = time.time()
    resultado = a_estrela(tabuleiro)
    fim = time.time()

    print("\nResultado:")
    print("Jogadas encontradas:", resultado if resultado is not None else "Não encontrado")
    print("Tempo:", round((fim - inicio) * 1000, 2), "ms")