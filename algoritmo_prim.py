import heapq
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

class AlgoritmoPrim:
    '''Implementa o algoritmo de Prim para encontrar a Árvore Geradora Mínima.'''

    def __init__(self, operacoes_grafo):
        '''Inicializa o algoritmo de Prim.'''
        self.operacoes = operacoes_grafo
        self.agm = None
        self.peso_total_agm = 0
        self.historico_prim = []
        
    def executar_prim(self, vertice_inicial=None, modo_silencioso=False):
        '''Executa o algoritmo de Prim para construir a AGM.'''
        if not self.operacoes.grafo.vertices:
            return [], 0, []
            
        if vertice_inicial is None or vertice_inicial not in self.operacoes.grafo.vertices:
            vertice_inicial = list(self.operacoes.grafo.vertices)[0]
        
        # Inicialização das estruturas principais
        vertices_na_agm = {vertice_inicial}
        arestas_agm = []
        peso_total = 0
        historico = []
        
        # Heap para sempre escolher a aresta de menor peso
        heap_arestas = []
        
        # Adiciona arestas do vértice inicial ao heap
        for id_aresta, (v, w, peso) in self.operacoes.grafo.arestas.items():
            if v == vertice_inicial:
                heapq.heappush(heap_arestas, (peso, v, w, id_aresta))
            elif w == vertice_inicial:
                heapq.heappush(heap_arestas, (peso, w, v, id_aresta))
        
        passo = 1
        
        # Loop principal: constrói a AGM escolhendo sempre a menor aresta
        while heap_arestas and len(vertices_na_agm) < len(self.operacoes.grafo.vertices):
            peso_atual, v_origem, v_destino, id_aresta = heapq.heappop(heap_arestas) # Pega a aresta de menor peso
            
            if v_destino in vertices_na_agm:
                continue
            
            # Adiciona aresta e vértice à AGM
            arestas_agm.append((v_origem, v_destino, peso_atual, id_aresta))
            vertices_na_agm.add(v_destino)
            peso_total += peso_atual
            
            historico.append({
                'passo': passo,
                'aresta_adicionada': (v_origem, v_destino, peso_atual, id_aresta),
                'vertices_na_agm': vertices_na_agm.copy(),
                'arestas_na_agm': arestas_agm.copy(),
                'peso_acumulado': peso_total
            })
            
            # Adiciona novas arestas do vértice recém-incluído
            for id_nova_aresta, (v, w, peso) in self.operacoes.grafo.arestas.items():
                if v == v_destino and w not in vertices_na_agm:
                    heapq.heappush(heap_arestas, (peso, v, w, id_nova_aresta))
                elif w == v_destino and v not in vertices_na_agm:
                    heapq.heappush(heap_arestas, (peso, w, v, id_nova_aresta))
            
            passo += 1
        
        self.agm = arestas_agm
        self.peso_total_agm = peso_total
        self.historico_prim = historico
        
        return historico