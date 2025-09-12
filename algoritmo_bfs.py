import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from collections import deque
import numpy as np

class AlgoritmoBFS:
    def __init__(self, operacoes_grafo):
        '''Inicializa o algoritmo BFS.'''
        self.operacoes = operacoes_grafo
        self.arvore_bfs = []
        self.arestas_exploradas = []
        self.ordem_visitacao = []
        self.historico = []
        self.vertice_inicial = None
        
    def executar_bfs(self, vertice_inicial=None, modo_silencioso=False):
        '''Executa o algoritmo de Busca em Largura (BFS).'''
        # Validação básica: grafo deve ter pelo menos um vértice
        if not self.operacoes.grafo.vertices:
            return [], []
            
        # Se não especificou vértice inicial, escolhe o primeiro disponível
        if vertice_inicial is None:
            vertice_inicial = list(self.operacoes.grafo.vertices)[0]
        elif vertice_inicial not in self.operacoes.grafo.vertices:
            return [], []
            
        self.vertice_inicial = vertice_inicial
        
        # Limpa estruturas anteriores para nova execução
        self.arvore_bfs = []
        self.arestas_exploradas = []
        self.ordem_visitacao = []
        self.historico = []
        
        # ESTRUTURAS FUNDAMENTAIS DO BFS:
        # Fila FIFO garante exploração por níveis de distância
        fila = deque([vertice_inicial])
        # Conjunto para verificação rápida O(1) de vértices já processados
        vertices_marcados = {vertice_inicial}
        # Evita reprocessamento de arestas já analisadas
        arestas_exploradas_set = set()
        
        # Primeiro vértice já é considerado visitado
        self.ordem_visitacao.append(vertice_inicial)
        
        self._adicionar_historico(f"Iniciando BFS com vértice: {vertice_inicial}")
        self._adicionar_historico(f"Fila inicial: [{vertice_inicial}]")
        self._adicionar_historico(f"Vértices marcados: {{{vertice_inicial}}}")
        
        passo = 1
        
        # LOOP PRINCIPAL: processa até fila ficar vazia
        while fila:
            # Remove vértice da frente da fila
            v = fila.popleft()
            
            self._adicionar_historico(f"Passo {passo}: Processando vértice '{v}'")
            self._adicionar_historico(f"   Removido da fila: {v}")
            self._adicionar_historico(f"   Fila restante: {list(fila)}")
            
            # Ordena vizinhos para resultado determinístico
            vizinhos = sorted(self.operacoes.grafo.vizinhos(v))
            self._adicionar_historico(f"   Vizinhos de '{v}': {vizinhos}")
            
            # Analisa cada vizinho do vértice atual
            for w in vizinhos:
                aresta_id = self._encontrar_aresta_entre(v, w)
                # Normaliza tupla da aresta para evitar duplicatas (A,B) vs (B,A)
                aresta_tuple = (v, w) if (v, w) not in arestas_exploradas_set else (w, v)
                
                # CASO 1: Vizinho ainda não foi descoberto
                if w not in vertices_marcados:
                    # Esta aresta será parte da árvore BFS - primeira descoberta deste vértice
                    # garante que chegamos aqui pelo caminho com menor número de arestas
                    self.arvore_bfs.append((v, w, aresta_id))
                    self.arestas_exploradas.append((v, w, aresta_id, "arvore"))
                    
                    # Adiciona vizinho ao FINAL da fila (FIFO)
                    fila.append(w)
                    vertices_marcados.add(w)
                    self.ordem_visitacao.append(w)
                    arestas_exploradas_set.add(aresta_tuple)
                    
                    self._adicionar_historico(f"   Aresta ({v},{w}) adicionada à árvore")
                    self._adicionar_historico(f"   '{w}' marcado e adicionado à fila")
                    self._adicionar_historico(f"   Fila agora: {list(fila)}")
                    
                # CASO 2: Vizinho já descoberto, mas aresta ainda não processada
                elif aresta_tuple not in arestas_exploradas_set and (w, v) not in arestas_exploradas_set:
                    # Aresta não contribui para árvore (criaria ciclo)
                    self.arestas_exploradas.append((v, w, aresta_id, "nao-arvore"))
                    arestas_exploradas_set.add(aresta_tuple)
                    
                    self._adicionar_historico(f"   Aresta ({v},{w}) explorada (não-árvore)")
            
            self._adicionar_historico(f"   Vértices marcados: {sorted(vertices_marcados)}")
            self._adicionar_historico(f"   Fila final do passo: {list(fila)}")
            self._adicionar_historico("")
            
            passo += 1
        
        self._adicionar_historico("Busca em Largura concluída!")
        self._adicionar_historico(f"Total de arestas na árvore: {len(self.arvore_bfs)}")
        self._adicionar_historico(f"Ordem de visitação: {' → '.join(self.ordem_visitacao)}")
        
        return self.arvore_bfs, self.ordem_visitacao
    
    def _encontrar_aresta_entre(self, v1, v2):
        '''Encontra o ID da aresta entre dois vértices.'''
        for aresta_id, (v, w, peso) in self.operacoes.grafo.arestas.items():
            # Verifica ambas as direções pois grafo pode ser não-dirigido
            if (v == v1 and w == v2) or (v == v2 and w == v1):
                return aresta_id
        return None
    
    def _adicionar_historico(self, mensagem):
        '''Adiciona uma mensagem ao histórico para debug e acompanhamento.'''
        self.historico.append(mensagem)