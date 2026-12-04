# SIGIC – Aurora Siger

## Sobre o projeto

Projeto acadêmico desenvolvido para o curso de Ciência da Computação da FIAP. O SIGIC – Aurora Siger simula uma infraestrutura integrada de módulos operacionais, utilizando teoria dos grafos para analisar conexões, encontrar rotas de menor distância, simular falhas e distribuir energia conforme prioridades operacionais.

Os dados utilizados são fictícios e destinados à simulação acadêmica.

## Objetivos

- Representar a infraestrutura por meio de um grafo não direcionado e ponderado.
- Aplicar algoritmos de busca e de caminho mínimo.
- Avaliar a conectividade da rede diante de falhas.
- Simular a distribuição de energia considerando demanda, prioridade e perdas.
- Relacionar eficiência energética e continuidade operacional aos princípios ESG.

## Tecnologias e conceitos utilizados

- Python 3, sem dependências externas.
- Interface textual executada no terminal.
- Listas, dicionários, tuplas, funções, estruturas condicionais e de repetição.
- Listas e matriz de adjacência, filas, recursividade e teoria dos grafos.
- BFS (busca em largura), DFS (busca em profundidade) e algoritmo de Dijkstra.
- Modelagem matemática de perdas energéticas e tratamento de entradas inválidas.

## Estrutura da rede

A rede possui oito vértices e onze arestas bidirecionais com pesos positivos, representando distâncias em metros.

| Código | Módulo | Consumo (kW) | Prioridade |
|---|---|---:|---:|
| E | Armazenamento de energia | 2 | 0 |
| C | Centro de controle | 5 | 1 |
| H | Habitação | 12 | 1 |
| A | Agricultura | 8 | 2 |
| L | Laboratório científico | 6 | 3 |
| T | Comunicação | 4 | 2 |
| M | Suporte médico | 7 | 1 |
| O | Produção de oxigênio | 10 | 0 |

A prioridade 0 é a mais alta. O armazenamento possui capacidade de 200 kWh. A demanda total dos módulos durante uma hora é de 54 kWh, antes das perdas.

## Funcionalidades

| Opção | Funcionalidade |
|---|---|
| 1 | Visualizar a rede e as distâncias entre módulos. |
| 2 | Consultar informações de um módulo. |
| 3 | Exibir a matriz de adjacência ponderada. |
| 4 | Executar BFS a partir de um módulo escolhido. |
| 5 | Executar DFS a partir de um módulo escolhido. |
| 6 | Calcular o caminho de menor distância com Dijkstra. |
| 7 | Simular a remoção de uma conexão, avaliar a conectividade e redistribuir uma reserva de 35 kWh. |
| 8 | Identificar conexões críticas. |
| 9 | Apresentar cálculos de perdas e eficiência energética. |
| 10 | Distribuir uma reserva de energia entre 0 e 200 kWh. |
| 11 | Apresentar considerações qualitativas ESG. |
| 0 | Encerrar o sistema. |

## Algoritmos aplicados

**BFS — Busca em largura:** utiliza uma fila FIFO para visitar os vértices por níveis, considerando a quantidade de conexões percorridas.

**DFS — Busca em profundidade:** utiliza recursividade para explorar os caminhos do grafo antes de retornar e visitar outros vértices.

**Dijkstra:** calcula o caminho de menor distância entre dois módulos, considerando os pesos positivos das arestas. A implementação utiliza listas e dicionários, sem bibliotecas externas.

**Conexões críticas:** cada aresta é removida temporariamente e a BFS verifica se todos os módulos continuam acessíveis a partir do armazenamento de energia.

## Modelagem matemática e energética

A perda simulada para um envio de 10 kWh é definida pela função:

```text
L(d) = 0,001 × d
L'(d) = 0,001 kWh/m
```

Onde `d` representa a distância em metros e `L(d)` representa a perda em kWh.

A eficiência é calculada por:

```text
Eficiência (%) = 100 × 10 / (10 + L(d))
```

Na distribuição de energia, o sistema considera a demanda de cada módulo durante uma hora e uma perda proporcional de 0,01% por metro:

```text
Custo energético = demanda × (1 + 0,0001 × distância)
```

A distribuição respeita a ordem de prioridade e exige energia suficiente para atender integralmente cada módulo. Quando um módulo não pode ser atendido, o algoritmo impede o atendimento de módulos de prioridade inferior. Ao final, apresenta a reserva restante, os módulos atendidos e os alertas operacionais.

## Exemplos de resultados

- BFS a partir de E: `E → C → H → O → T → M → A → L`.
- DFS a partir de E: `E → C → H → A → O → M → T → L`.
- Menor rota de E até M: `E → C → M`, com 40 metros.
- Conexão crítica: `T — L`. Sua remoção isola o laboratório científico.
- A rota de 40 metros apresenta perda de 0,040 kWh por envio de 10 kWh, enquanto a rota alternativa de 75 metros apresenta perda de 0,075 kWh. A economia simulada é de 0,035 kWh por envio.

As simulações de falhas não alteram permanentemente a rede original.

## Sustentabilidade e ESG

- **Environmental (Ambiental):** redução de perdas energéticas e planejamento de rotas redundantes.
- **Social:** priorização de serviços essenciais, incluindo oxigênio, habitação, saúde e controle.
- **Governance (Governança):** critérios de prioridade, registro de decisões e revisão humana como práticas recomendadas.

O programa apresenta essas considerações qualitativamente; não implementa um sistema de auditoria ou registro persistente de decisões.

## Como executar

1. Instale o Python 3, caso ainda não esteja instalado.
2. Baixe o arquivo do código-fonte e salve-o com o nome `codigo_fonte.py`.
3. Abra o terminal na pasta em que o arquivo está salvo.
4. Execute:

```bash
python3 codigo_fonte.py
```

No Windows, também é possível utilizar:

```bash
python codigo_fonte.py
```

5. Escolha uma opção do menu. Para finalizar, digite `0`.

Não é necessário instalar bibliotecas adicionais.

## Estrutura sugerida do repositório

```text
SIGIC/
├── codigo_fonte.py
└── README.md
```

## Aprendizados

O desenvolvimento deste projeto permitiu trabalhar a relação entre programação, estruturas de dados, matemática e problemas de infraestrutura. A representação por grafos possibilitou compreender como as conexões entre módulos influenciam o funcionamento da rede. Os algoritmos de busca e de caminho mínimo demonstram diferentes estratégias para explorar conexões e selecionar rotas eficientes.

A simulação de falhas e a distribuição de energia também permitem estudar a importância da continuidade operacional, da definição de prioridades e do uso responsável de recursos.

## Limitações e possibilidades de evolução

O sistema utiliza dados fictícios, distâncias fixas, um modelo simplificado de perdas e uma simulação de atendimento energético por uma hora. A interface é textual e não há integração com sensores, banco de dados ou equipamentos reais. Como possibilidades futuras, podem ser estudados uma interface gráfica, armazenamento de históricos e simulações com demandas variáveis.

## Instituição

FIAP — Ciência da Computação

Projeto desenvolvido para fins acadêmicos.
