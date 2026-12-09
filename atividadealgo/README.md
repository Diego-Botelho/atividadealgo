# Algoritmo de Dijkstra

Implementação do algoritmo de Dijkstra em Python para encontrar o caminho mais curto em um grafo ponderado com pesos não-negativos.

## Sobre o Projeto

Este projeto demonstra o funcionamento do algoritmo de Dijkstra, um dos algoritmos clássicos de grafos utilizados em:

- Sistemas de navegação (GPS)
- Roteamento de redes de computadores
- Jogos (pathfinding)
- Logística e otimização de rotas

## Como Executar

1. Certifique-se de ter o Python 3 instalado
2. Execute o arquivo:

```bash
python dijkstra.py
```

3. Digite o vértice de origem e o vértice de destino quando solicitado

## Exemplo de Uso

```
Vértices disponíveis: A, B, C, D, E, F

Digite o vértice de ORIGEM (ex: A): A
Digite o vértice de DESTINO (ex: F): F

Caminho mais curto: A → C → B → D → E → F
Distância total: 13
```

## Estrutura do Código

- `dijkstra()`: Implementa o algoritmo principal usando fila de prioridade (`heapq`)
- `reconstruct_path()`: Reconstrói o caminho a partir dos predecessores
- `main()`: Interface interativa para testar o algoritmo

## Complexidade

- **Tempo**: O((V + E) log V) com heap binário
- **Espaço**: O(V)

## Requisitos

- Python 3.6 ou superior
- Nenhuma dependência externa (usa apenas a biblioteca padrão)

## Autor

Projeto desenvolvido para apresentação sobre Grafos e Estruturas de Dados.
