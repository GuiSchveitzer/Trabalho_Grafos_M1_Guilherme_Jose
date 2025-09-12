import matplotlib.pyplot as plt
import networkx as nx
from collections import deque

class AlgoritmoDFS:
    def __init__(self, operacoes):
        '''Inicializa o algoritmo DFS.'''
        self.operacoes = operacoes
        self.arvore_dfs = None
        self.ordem_visitacao = None
        self.historico = []
        
        self.vertices_marcados = set()
        self.arestas_exploradas = set()
        self.arestas_arvore = []
        self.historico_visitacao = []

    def executar_dfs(self, vertice_inicial=None, modo_silencioso=False):
        '''Executa o algoritmo de Busca em Profundidade (DFS).'''
        if not self.operacoes.grafo.vertices:
            return [], []
        
        if vertice_inicial is None:
            vertice_inicial = sorted(list(self.operacoes.grafo.vertices))[0]
        elif vertice_inicial not in self.operacoes.grafo.vertices:
            return [], []
        
        self.vertices_marcados = set()
        self.arestas_exploradas = set()
        self.arestas_arvore = []
        self.historico_visitacao = []
        self.historico = []
        
        if not modo_silencioso:
            pass
        
        self._adicionar_historico(f"Busca em Profundidade (DFS) iniciada do vértice '{vertice_inicial}'")
        self._adicionar_historico("=" * 50)
        
        self._dfs_recursivo(vertice_inicial, modo_silencioso)
        
        vertices_nao_visitados = set(self.operacoes.grafo.vertices) - self.vertices_marcados
        if vertices_nao_visitados:
            if not modo_silencioso:
                pass
            self._adicionar_historico(f"Vértices não alcançados: {sorted(vertices_nao_visitados)}")
        
        self.arvore_dfs = self.arestas_arvore.copy()
        self.ordem_visitacao = self.historico_visitacao.copy()
        
        if not modo_silencioso:
            pass
        
        self._adicionar_historico("=" * 50)
        self._adicionar_historico(f"DFS concluída - {len(self.arestas_arvore)} arestas na árvore")
        self._adicionar_historico(f"Ordem final: {' → '.join(self.ordem_visitacao)}")
        
        return self.arestas_arvore, self.ordem_visitacao

    def _dfs_recursivo(self, v, modo_silencioso=False):
        '''Implementação recursiva do DFS seguindo o procedimento BP(v).'''
        self.vertices_marcados.add(v)
        self.historico_visitacao.append(v)
        
        if not modo_silencioso:
            pass
        
        self._adicionar_historico(f"BP({v}): Vértice '{v}' marcado")
        self._adicionar_historico(f"   Vertices marcados até agora: {sorted(self.vertices_marcados)}")
        
        vizinhos = sorted(self.operacoes.grafo.vizinhos(v))
        
        if not modo_silencioso:
            pass
        
        self._adicionar_historico(f"   T({v}) = {vizinhos}")
        
        for w in vizinhos:
            aresta_tuple = tuple(sorted([v, w]))
            
            if w not in self.vertices_marcados:
                if not modo_silencioso:
                    pass
                
                self._adicionar_historico(f"   → {w} não marcado")
                self._adicionar_historico(f"   → Explorando aresta ({v},{w})")
                
                self.arestas_exploradas.add(aresta_tuple)
                aresta_id = self._encontrar_aresta_entre(v, w)
                self.arestas_arvore.append((v, w, aresta_id))
                
                if not modo_silencioso:
                    pass
                
                self._adicionar_historico(f"   Aresta ({v},{w}) explorada e adicionada à árvore")
                
                if not modo_silencioso:
                    pass
                
                self._adicionar_historico(f"   Chamada recursiva: BP({w})")
                self._dfs_recursivo(w, modo_silencioso)
                
                if not modo_silencioso:
                    pass
                
                self._adicionar_historico(f"   Retorno de BP({w}) para BP({v})")
                
            else:
                if aresta_tuple not in self.arestas_exploradas:
                    if not modo_silencioso:
                        pass
                    
                    self._adicionar_historico(f"   → {w} já marcado")
                    self._adicionar_historico(f"   → Explorando aresta ({v},{w}) - aresta de retorno")
                    
                    self.arestas_exploradas.add(aresta_tuple)
                    
                    if not modo_silencioso:
                        pass
                    
                    self._adicionar_historico(f"   Aresta ({v},{w}) explorada como aresta de retorno")
                else:
                    if not modo_silencioso:
                        pass
                    
                    self._adicionar_historico(f"   → Aresta ({v},{w}) já explorada anteriormente")
        
        if not modo_silencioso:
            pass
        
        self._adicionar_historico(f"BP({v}) finalizado")

    def _adicionar_historico(self, mensagem):
        '''Adiciona mensagem ao histórico do algoritmo.'''
        self.historico.append(mensagem)

    def _encontrar_aresta_entre(self, v, w):
        '''Encontra o ID da aresta entre dois vértices.'''
        for id_aresta, (a, b, peso) in self.operacoes.grafo.arestas.items():
            if (a == v and b == w) or (a == w and b == v):
                return id_aresta
        return None