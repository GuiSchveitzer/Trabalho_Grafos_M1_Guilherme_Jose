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
        # Validação inicial: grafo deve conter vértices
        if not self.operacoes.grafo.vertices:
            return [], []
        
        # Escolha do vértice inicial - se não especificado, usa o primeiro em ordem
        if vertice_inicial is None:
            vertice_inicial = sorted(list(self.operacoes.grafo.vertices))[0]
        elif vertice_inicial not in self.operacoes.grafo.vertices:
            return [], []
        
        # Inicialização das estruturas de controle para nova execução
        self.vertices_marcados = set()
        self.arestas_exploradas = set()
        self.arestas_arvore = []
        self.historico_visitacao = []
        self.historico = []
        
        self._adicionar_historico(f"Busca em Profundidade (DFS) iniciada do vértice '{vertice_inicial}'")
        self._adicionar_historico("=" * 50)
        
        # Inicia a exploração recursiva - característica fundamental do DFS
        self._dfs_recursivo(vertice_inicial, modo_silencioso)
        
        # Verifica se existem vértices não alcançados (grafo desconexo)
        vertices_nao_visitados = set(self.operacoes.grafo.vertices) - self.vertices_marcados
        if vertices_nao_visitados:
            self._adicionar_historico(f"Vértices não alcançados: {sorted(vertices_nao_visitados)}")
        
        # Prepara resultados finais
        self.arvore_dfs = self.arestas_arvore.copy()
        self.ordem_visitacao = self.historico_visitacao.copy()
        
        self._adicionar_historico("=" * 50)
        self._adicionar_historico(f"DFS concluída - {len(self.arestas_arvore)} arestas na árvore")
        self._adicionar_historico(f"Ordem final: {' → '.join(self.ordem_visitacao)}")
        
        return self.arestas_arvore, self.ordem_visitacao

    def _dfs_recursivo(self, v, modo_silencioso=False):
        '''Implementação recursiva do DFS.'''
        
        # MARCA O VÉRTICE: primeira ação ao visitar um vértice
        self.vertices_marcados.add(v)
        self.historico_visitacao.append(v)
        
        self._adicionar_historico(f"BP({v}): Vértice '{v}' marcado")
        self._adicionar_historico(f"   Vertices marcados até agora: {sorted(self.vertices_marcados)}")
        
        # Obtém todos os vizinhos do vértice atual
        vizinhos = sorted(self.operacoes.grafo.vizinhos(v))
        
        self._adicionar_historico(f"   T({v}) = {vizinhos}")
        
        # EXPLORA CADA VIZINHO: característica recursiva do DFS
        for w in vizinhos:
            # Normaliza aresta para evitar duplicatas (A,B) = (B,A)
            aresta_tuple = tuple(sorted([v, w]))
            
            # Caso 1: Vizinho não foi visitado - RECURSÃO ACONTECE AQUI
            if w not in self.vertices_marcados:
                self._adicionar_historico(f"   → {w} não marcado")
                self._adicionar_historico(f"   → Explorando aresta ({v},{w})")
                
                # Marca aresta como explorada e adiciona à árvore DFS
                self.arestas_exploradas.add(aresta_tuple)
                aresta_id = self._encontrar_aresta_entre(v, w)
                self.arestas_arvore.append((v, w, aresta_id))
                
                self._adicionar_historico(f"   Aresta ({v},{w}) explorada e adicionada à árvore")
                
                self._adicionar_historico(f"   Chamada recursiva: BP({w})")
                self._dfs_recursivo(w, modo_silencioso) #chama recursivamente o método
                
                # Retorno: volta da recursão para continuar explorando outros vizinhos
                self._adicionar_historico(f"   Retorno de BP({w}) para BP({v})")
                
            else:
                # Caso 2: Vizinho já visitado - pode ser aresta de retorno
                if aresta_tuple not in self.arestas_exploradas:
                    self._adicionar_historico(f"   → {w} já marcado")
                    self._adicionar_historico(f"   → Explorando aresta ({v},{w}) - aresta de retorno")
                    
                    # Marca como explorada mas não adiciona à árvore (criaria ciclo)
                    self.arestas_exploradas.add(aresta_tuple)
                    
                    self._adicionar_historico(f"   Aresta ({v},{w}) explorada como aresta de retorno")
                else:
                    self._adicionar_historico(f"   → Aresta ({v},{w}) já explorada anteriormente")
        
        self._adicionar_historico(f"BP({v}) finalizado")

    def _adicionar_historico(self, mensagem):
        '''Adiciona mensagem ao histórico do algoritmo '''
        self.historico.append(mensagem)

    def _encontrar_aresta_entre(self, v, w):
        '''Encontra o ID da aresta entre dois vértices específicos.'''
        for id_aresta, (a, b, peso) in self.operacoes.grafo.arestas.items():
            # Verifica ambas as direções para grafos não-dirigidos
            if (a == v and b == w) or (a == w and b == v):
                return id_aresta
        return None