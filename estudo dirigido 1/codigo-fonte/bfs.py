import time
from collections import deque
import random
import copy

# Gera tabuleiro 
def gerar_tabuleiro(n):
    return [[random.randint(0, 1) for _ in range(n)] for _ in range(n)]

# Verifica se todas as luzes estão ligadas
def objetivo(tab):
    return all(cell == 1 for row in tab for cell in row)


def clicar(tab, i, j):
    n = len(tab)
    novo = copy.deepcopy(tab)
    
    for x, y in [(i,j), (i-1,j), (i+1,j), (i,j-1), (i,j+1)]:
        if 0 <= x < n and 0 <= y < n:
            novo[x][y] ^= 1  # troca 0 ↔ 1
    
    return novo


def to_tuple(tab):
    return tuple(tuple(row) for row in tab)

# BFS
def bfs(tab_inicial):
    n = len(tab_inicial)
    fila = deque()
    visitados = set()

    fila.append((tab_inicial, 0))  # (estado, passos)
    visitados.add(to_tuple(tab_inicial))

    while fila:
        atual, passos = fila.popleft()

        if objetivo(atual):
            return passos

        for i in range(n):
            for j in range(n):
                novo = clicar(atual, i, j)
                t = to_tuple(novo)

                if t not in visitados:
                    visitados.add(t)
                    fila.append((novo, passos + 1))

    return None  # não encontrou solução

# -------- TESTE --------
if __name__ == "__main__":
    n = 5 # muda aqui para mudar tabela
    
    tabuleiro = gerar_tabuleiro(n)

    print("Tabuleiro inicial:")
    for linha in tabuleiro:
        print(linha)

    inicio = time.time()
    resultado = bfs(tabuleiro)
    fim = time.time()

    print("\nResultado:")
    print("Jogadas mínimas:", resultado)
    print("Tempo:", round((fim - inicio) * 1000, 2), "ms")