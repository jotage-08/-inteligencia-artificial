import time
import random
import copy

# Gera tabuleiro 
def gerar_tabuleiro(n):
    return [[random.randint(0, 1) for _ in range(n)] for _ in range(n)]

# Verifica se todas as luzes estão ligadas
def objetivo(tab):
    return all(cell == 1 for row in tab for cell in row)


def heuristica(tab):
    return sum(cell == 0 for row in tab for cell in row)


def clicar(tab, i, j):
    n = len(tab)
    novo = copy.deepcopy(tab)

    for x, y in [(i,j), (i-1,j), (i+1,j), (i,j-1), (i,j+1)]:
        if 0 <= x < n and 0 <= y < n:
            novo[x][y] ^= 1

    return novo

# Hill Climbing
def hill_climbing(tab_inicial, max_passos=1000):
    atual = tab_inicial
    passos = 0

    while passos < max_passos:
        if objetivo(atual):
            return passos

        n = len(atual)
        melhor = atual
        melhor_h = heuristica(atual)

        # testa todos os vizinhos
        for i in range(n):
            for j in range(n):
                novo = clicar(atual, i, j)
                h = heuristica(novo)

                if h < melhor_h:
                    melhor = novo
                    melhor_h = h

        # se não encontrou melhora → para
        if melhor_h >= heuristica(atual):
            return None

        atual = melhor
        passos += 1

    return None

# -------- TESTE --------
if __name__ == "__main__":
    n = 5  # muda aqui para mudar tabela


    tabuleiro = gerar_tabuleiro(n)

    print("Tabuleiro inicial:")
    for linha in tabuleiro:
        print(linha)

    inicio = time.time()
    resultado = hill_climbing(tabuleiro)
    fim = time.time()

    print("\nResultado:")
    print("Jogadas encontradas:", resultado if resultado is not None else "Não encontrado")
    print("Tempo:", round((fim - inicio) * 1000, 2), "ms")