# SIGIC - Aurora Siger | Dados fictícios para simulação acadêmica
# Potência em kW, energia em kWh, distâncias em metros.
MODULOS = {
    'E': {'nome':'Armazenamento de energia','consumo':2,'prioridade':0,'capacidade':200,'comunicacao':'Contínua','status':'Ativo'},
    'C': {'nome':'Centro de controle','consumo':5,'prioridade':1,'capacidade':0,'comunicacao':'Contínua','status':'Ativo'},
    'H': {'nome':'Habitação','consumo':12,'prioridade':1,'capacidade':0,'comunicacao':'Alta','status':'Ativo'},
    'A': {'nome':'Agricultura','consumo':8,'prioridade':2,'capacidade':0,'comunicacao':'Média','status':'Ativo'},
    'L': {'nome':'Laboratório científico','consumo':6,'prioridade':3,'capacidade':0,'comunicacao':'Média','status':'Ativo'},
    'T': {'nome':'Comunicação','consumo':4,'prioridade':2,'capacidade':0,'comunicacao':'Contínua','status':'Ativo'},
    'M': {'nome':'Suporte médico','consumo':7,'prioridade':1,'capacidade':0,'comunicacao':'Alta','status':'Ativo'},
    'O': {'nome':'Produção de oxigênio','consumo':10,'prioridade':0,'capacidade':0,'comunicacao':'Contínua','status':'Ativo'}
}
# Lista de tuplas: cada ligação bidirecional tem um peso positivo fixo.
CONEXOES = [('E','C',20),('E','H',40),('E','O',30),('C','H',15),('C','T',25),('C','M',20),('H','A',30),('A','O',25),('O','M',15),('T','M',35),('T','L',20)]
IDS = list(MODULOS)

# Grafo não direcionado como lista de adjacência em dicionário.
def criar_grafo(falha=None):
    grafo = {m: [] for m in IDS}
    for a,b,peso in CONEXOES:
        if falha == (a,b) or falha == (b,a):
            continue
        grafo[a].append((b,peso))
        grafo[b].append((a,peso))
    return grafo

def matriz(grafo):
    tabela = [[0 for _ in IDS] for _ in IDS]
    for a in IDS:
        for b,peso in grafo[a]:
            tabela[IDS.index(a)][IDS.index(b)] = peso
    return tabela

# BFS: fila FIFO, visita por níveis de distância em número de arestas.
def bfs(grafo, inicio):
    fila = [inicio]
    visitados = [inicio]
    while fila:
        atual = fila.pop(0)
        for vizinho,peso in grafo[atual]:
            if vizinho not in visitados:
                visitados.append(vizinho)
                fila.append(vizinho)
    return visitados

# DFS: exploração em profundidade por chamadas recursivas.
def dfs(grafo, inicio):
    visitados = []
    def visitar(atual):
        visitados.append(atual)
        for vizinho,peso in grafo[atual]:
            if vizinho not in visitados:
                visitar(vizinho)
    visitar(inicio)
    return visitados

# Dijkstra sem bibliotecas: seleciona o menor custo ainda não processado.
def dijkstra(grafo, inicio, destino):
    dist = {m: float('inf') for m in IDS}
    anterior = {m: None for m in IDS}
    pendentes = IDS.copy()
    dist[inicio] = 0
    while pendentes:
        atual = min(pendentes, key=lambda m: dist[m])
        if dist[atual] == float('inf'):
            break
        pendentes.remove(atual)
        if atual == destino:
            break
        for vizinho,peso in grafo[atual]:
            novo = dist[atual] + peso
            if novo < dist[vizinho]:
                dist[vizinho] = novo
                anterior[vizinho] = atual
    if dist[destino] == float('inf'):
        return [], dist[destino]
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = anterior[atual]
    return caminho[::-1], dist[destino]

# Uma aresta é crítica se sua retirada desconectar a rede inicialmente conexa.
def criticas():
    resultado = []
    for a,b,peso in CONEXOES:
        if len(bfs(criar_grafo((a,b)), 'E')) < len(IDS):
            resultado.append((a,b))
    return resultado

def mostrar_rede(grafo):
    for m in IDS:
        print(m, MODULOS[m]['nome'], ':', ', '.join(f'{v} ({p} m)' for v,p in grafo[m]) or 'isolado')

def mostrar_rota(grafo, a, b):
    caminho, custo = dijkstra(grafo,a,b)
    if caminho:
        print('Rota:', ' -> '.join(caminho), '| Distância:', custo, 'm')
    else:
        print('Sem rota disponível.')
    return caminho,custo

# Modelo simplificado: perda de 0,001 kWh por metro, por envio de 10 kWh.
def perda(distancia):
    return 0.001 * distancia

def energia(grafo, disponivel):
    # Estratégia de prioridade: só aloca a demanda integral por uma hora.
    # Reserva inclui perda simulada de 0,01% por metro da energia enviada.
    saldo = disponivel
    atendidos = []
    bloqueio = 99
    for m in sorted(IDS, key=lambda x: MODULOS[x]['prioridade']):
        caminho,d = dijkstra(grafo,'E',m)
        demanda = MODULOS[m]['consumo']
        custo = demanda * (1 + 0.0001*d) if caminho else float('inf')
        if MODULOS[m]['prioridade'] <= bloqueio and caminho and custo <= saldo + 1e-9:
            saldo -= custo
            atendidos.append(m)
            print(f'{m}: atendido | custo {custo:.3f} kWh')
        else:
            bloqueio = min(bloqueio, MODULOS[m]['prioridade'])
            print(f'{m}: não atendido | alerta operacional')
    print(f'Reserva restante: {saldo:.3f} kWh | Atendimento: {len(atendidos)}/{len(IDS)}')
    return atendidos,saldo

def escolher(mensagem):
    m = input(mensagem).strip().upper()
    if m not in IDS:
        print('Módulo inválido. Use:', ', '.join(IDS))
        return None
    return m

def menu():
    grafo = criar_grafo()
    while True:
        print("=" *30)
        print("    SIGIC | AURORA SIGER")
        print("=" *30)
        print("\n1 - Visualizar rede")
        print("2 - Consultar módulo")
        print("3 - Matriz de adjacência")
        print("4 - Busca em largura (BFS)")
        print("5 - Busca em profundidade (DFS)")
        print("6 - Algoritmo de Dijkstra")
        print("7 - Simular falha")
        print("8 - Conexões críticas")
        print("9 - Modelagem e eficiência")
        print("10 - Distribuição de energia")
        print("11 - Indicadores ESG\n")
        print("0 - Sair do sistema")
        print("=" *30)

        opcao = input('Opção: ').strip()
        if opcao == '0':
            print('Sistema encerrado.'); break
        elif opcao == '1': mostrar_rede(grafo)
        elif opcao == '2':
            m = escolher('Código do módulo: ')
            if m:
                for chave,valor in MODULOS[m].items(): print(f'{chave}: {valor}')
                print('Conexões (m):', grafo[m])
        elif opcao == '3':
            print('     ' + ''.join(f'{m:>5}' for m in IDS))
            for m,linha in zip(IDS,matriz(grafo)):
                print(f'{m:>5}' + ''.join(f'{v:>5}' for v in linha))
            print('0 = sem ligação direta ou diagonal')
        elif opcao in ('4','5'):
            m = escolher('Origem: ')
            if m: print(' -> '.join(bfs(grafo,m) if opcao=='4' else dfs(grafo,m)))
        elif opcao == '6':
            a = escolher('Origem: '); b = escolher('Destino: ')
            if a and b: mostrar_rota(grafo,a,b)
        elif opcao == '7':
            a = escolher('Extremo 1 da falha: '); b = escolher('Extremo 2 da falha: ')
            if a and b and any(v==b for v,p in grafo[a]):
                sim = criar_grafo((a,b)); alcance = bfs(sim,'E')
                print('Módulos sem acesso à energia:', ', '.join(m for m in IDS if m not in alcance) or 'nenhum')
                print('Rota original E -> M:'); mostrar_rota(grafo,'E','M')
                print('Rota após falha E -> M:'); mostrar_rota(sim,'E','M')
                print('Distribuição com reserva de 35 kWh:'); energia(sim,35)
                print('Simulação encerrada; rede original preservada.')
            else: print('Conexão inexistente.')
        elif opcao == '8': print('Conexões críticas:', criticas() or 'nenhuma')
        elif opcao == '9':
            print('L(d)=0,001*d kWh por envio de 10 kWh; L\'(d)=0,001 kWh/m.')
            for d in (40,45,60): print(f'{d} m: perda {perda(d):.3f} kWh; eficiência {100*10/(10+perda(d)):.2f}%')
            print('Comparação E-C-M (40 m) vs E-H-C-M (75 m):')
            print(f'Economia: {perda(75)-perda(40):.3f} kWh por envio.')
            print('Demanda total em uma hora:', sum(v['consumo'] for v in MODULOS.values()), 'kWh antes das perdas.')
        elif opcao == '10':
            try:
                valor = float(input('Reserva disponível (0 a 200 kWh): ').replace(',','.'))
                if not 0 <= valor <= 200: print('Valor fora do intervalo.'); continue
                energia(grafo,valor)
            except ValueError: print('Digite um número válido.')
        elif opcao == '11':
            print('E: minimizar perdas e planejar rotas redundantes.\nS: priorizar oxigênio, habitação, saúde e controle.\nG: registrar decisões, critérios de prioridade e revisão humana.')
        else: print('Opção inválida.')

if __name__ == '__main__':
    menu()