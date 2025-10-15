# 🔹 Projeto: Caminho Hamiltoniano em Grafos

##  Descrição do Projeto

O objetivo deste projeto é **implementar em Python** um algoritmo capaz de **verificar e encontrar um Caminho Hamiltoniano** em um grafo **orientado ou não orientado**.  

Um **Caminho Hamiltoniano** é uma sequência de vértices em um grafo em que **cada vértice é visitado exatamente uma vez**. Encontrar esse caminho é um problema clássico da **Teoria dos Grafos** e está diretamente relacionado ao **Problema do Caixeiro Viajante (TSP)**.

---

## Explicação do Algoritmo (linha a linha)

### Estrutura geral do código
O algoritmo é implementado com **backtracking (busca recursiva)** e pequenas heurísticas para reduzir o tempo de execução.

1. **Classe `Grafo`**
   - Constrói o grafo com base no número de vértices (`n`) e na lista de arestas (`arestas`).
   - Se o grafo for **não dirigido**, cada aresta adiciona conexão nos dois sentidos.
   - Contém funções auxiliares como:
     - `grau(u)`: retorna o número de vizinhos de um vértice.
     - `conectado()`: verifica se o grafo é conexo (necessário para existência de caminho em não dirigidos).

2. **Função `escolher_proximo()`**
   - Escolhe o próximo vértice para explorar.
   - Dá preferência a vértices com **menor número de vizinhos disponíveis**, o que ajuda a reduzir o espaço de busca.

3. **Função `encontrar_caminho_hamiltoniano()`**
   - Recebe o grafo e tenta encontrar um caminho que passe por todos os vértices.
   - Utiliza **recursão e retrocesso (backtracking)**:
     - Adiciona um vértice ao caminho.
     - Marca como “usado”.
     - Se o caminho contiver todos os vértices, o caminho foi encontrado.
     - Caso contrário, tenta o próximo vértice.
     - Se não encontrar, volta (backtrack) e tenta outra rota.

4. **Bloco principal**
   - Cria um grafo de exemplo.
   - Executa a busca e imprime se o caminho existe, qual é, quantos estados foram explorados e o tempo total.

---

##  Como Executar o Projeto

###  Pré-requisitos
- Python 3.8 ou superior

### Execução
Salve o arquivo como `main.py` e execute no terminal:

```bash
python main.py
```

O programa exibirá:
```
Existe: True
Caminho: [0, 1, 2, 3]
Estados visitados: 4
Tempo (ms): 0.09
```

###  Alterar o grafo
Você pode modificar as arestas no final do arquivo:
```python
n = 4
arestas = [(0,1), (1,2), (2,3), (3,0)]
```
E mudar `dirigido=False` para `True` se quiser testar grafos direcionados.

---

## Relatório Técnico

###  Classes de Complexidade

| Classe | Descrição | Aplicação ao Caminho Hamiltoniano |
|--------|------------|-----------------------------------|
| **P** | Problemas resolvidos em tempo polinomial | Não se aplica (não há solução eficiente conhecida) |
| **NP** | Soluções podem ser verificadas em tempo polinomial | O Caminho Hamiltoniano pertence a essa classe, pois é fácil verificar se um caminho dado é válido |
| **NP-Completo** | Problemas NP para os quais todos os outros NP podem ser reduzidos | O problema do Caminho Hamiltoniano é **NP-Completo** |
| **NP-Difícil** | Problemas tão difíceis quanto os NP-Completo, mas cuja verificação pode não estar em NP | O **Problema do Caixeiro Viajante (TSP)** é NP-Difícil, e ele contém o Caminho Hamiltoniano como caso especial |

➡ **Conclusão:**  
O **Caminho Hamiltoniano** é **NP-Completo**, pois:
- Está em **NP** (podemos verificar facilmente se um caminho é válido).
- É tão difícil quanto o **TSP**, que é NP-Difícil.

---

###  Complexidade Assintótica de Tempo

O algoritmo usa **backtracking**, tentando todas as permutações possíveis de vértices.

- Para um grafo com `n` vértices:
  - Há `n!` possíveis caminhos.
  - Cada tentativa verifica conexões válidas entre vértices.

**Portanto:**  
\[
T(n) = O(n!)
\]

#### Como foi determinada
A análise foi feita por **contagem de operações recursivas**.  
Em cada chamada, o algoritmo tenta adicionar um novo vértice ao caminho.  
No pior caso, ele explora todas as combinações possíveis de vértices — totalizando `n!` caminhos potenciais.

---

### Aplicação do Teorema Mestre

O **Teorema Mestre** se aplica a **recorrências de divisão e conquista** (como Merge Sort).  
O algoritmo do Caminho Hamiltoniano **não se encaixa** nessa forma, pois:
- Ele **não divide** o problema em subproblemas independentes;
- Ele **explora todas as combinações possíveis** de forma sequencial.

➡ **Conclusão:**  
 O Teorema Mestre **não pode ser aplicado** aqui, pois não há decomposição regular em subproblemas.

---

### Análise dos Casos de Complexidade

| Caso | Descrição | Complexidade | Exemplo |
|------|------------|---------------|----------|
| **Melhor Caso** | O caminho é encontrado logo no início | O(n) | Grafo completamente conectado e caminho direto |
| **Caso Médio** | O algoritmo precisa tentar vários caminhos antes de achar um válido | O(n·n!) | Grafos parcialmente conectados |
| **Pior Caso** | Nenhum caminho existe e todas as permutações são testadas | O(n!) | Grafo esparso sem conexões suficientes |

➡ **Impacto:**  
O desempenho piora **exponencialmente** com o número de vértices, o que limita o uso prático a grafos pequenos (geralmente até 20 vértices).

---

## Conclusão

O algoritmo implementado demonstra, de forma prática, a dificuldade computacional do **problema do Caminho Hamiltoniano**, ilustrando o crescimento exponencial da busca.  
Apesar de sua ineficiência para grandes grafos, ele é uma ferramenta didática essencial para o estudo de **backtracking**, **NP-completude** e **Teoria dos Grafos**.
