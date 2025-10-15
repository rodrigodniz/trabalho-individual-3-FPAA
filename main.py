from dataclasses import dataclass
from typing import List, Optional, Tuple, Set
from collections import deque
import time

@dataclass
class Resultado:
    existe: bool
    caminho: Optional[List[int]]
    estados_visitados: int
    tempo_ms: float

class Grafo:
    def __init__(self, n: int, arestas: List[Tuple[int, int]], dirigido: bool = False):
        self.n = n
        self.dirigido = dirigido
        self.adj = [set() for _ in range(n)]
        for u, v in arestas:
            self.adicionar_aresta(u, v)

    def adicionar_aresta(self, u: int, v: int):
        self.adj[u].add(v)
        if not self.dirigido:
            self.adj[v].add(u)

    def grau(self, u: int) -> int:
        return len(self.adj[u])

    def conectado(self) -> bool:
        if self.dirigido:
            return True
        inicio = None
        for i in range(self.n):
            if self.grau(i) > 0 or self.n == 1:
                inicio = i
                break
        if inicio is None:
            return self.n <= 1
        vistos = {inicio}
        fila = deque([inicio])
        while fila:
            u = fila.popleft()
            for v in self.adj[u]:
                if v not in vistos:
                    vistos.add(v)
                    fila.append(v)
        com_arestas = {i for i in range(self.n) if self.grau(i) > 0 or self.n == 1}
        return com_arestas.issubset(vistos)

def escolher_proximo(caminho: List[int], usados: Set[int], g: Grafo) -> Optional[int]:
    if not caminho:
        return None
    ultimo = caminho[-1]
    candidatos = [v for v in g.adj[ultimo] if v not in usados]
    if not candidatos:
        return None
    def chave(v):
        restante = sum(1 for w in g.adj[v] if w not in usados)
        return (restante, g.grau(v))
    candidatos.sort(key=chave)
    return candidatos[0]

def encontrar_caminho_hamiltoniano(g: Grafo, inicio: Optional[int] = None, limite_tempo: float = 10.0) -> Resultado:
    t0 = time.perf_counter()
    visitados = 0

    if g.n == 0:
        return Resultado(False, None, 0, 0)
    if g.n == 1:
        return Resultado(True, [0], 0, 0)
    if not g.dirigido:
        for i in range(g.n):
            if g.grau(i) == 0:
                return Resultado(False, None, 0, 0)
        if not g.conectado():
            return Resultado(False, None, 0, 0)

    iniciais = [inicio] if inicio is not None else list(range(g.n))
    if inicio is None:
        iniciais.sort(key=lambda u: g.grau(u))

    usados = set()
    caminho = []

    def backtrack(u: int) -> bool:
        nonlocal visitados, t0
        if time.perf_counter() - t0 > limite_tempo:
            return False
        caminho.append(u)
        usados.add(u)
        visitados += 1
        if len(caminho) == g.n:
            return True
        prox = escolher_proximo(caminho, usados, g)
        if prox is not None:
            if backtrack(prox):
                return True
        else:
            for v in sorted((v for v in g.adj[u] if v not in usados), key=lambda x: g.grau(x)):
                if backtrack(v):
                    return True
        usados.remove(u)
        caminho.pop()
        return False

    for s in iniciais:
        usados.clear()
        caminho.clear()
        if backtrack(s):
            return Resultado(True, caminho.copy(), visitados, (time.perf_counter() - t0) * 1000)

    return Resultado(False, None, visitados, (time.perf_counter() - t0) * 1000)

if __name__ == "__main__":
    n = 4
    arestas = [(0,1),(1,2),(2,3),(3,0)]
    g = Grafo(n, arestas, dirigido=False)
    r = encontrar_caminho_hamiltoniano(g)
    print("Existe:", r.existe)
    print("Caminho:", r.caminho)
    print("Estados visitados:", r.estados_visitados)
    print("Tempo (ms):", round(r.tempo_ms, 2))
