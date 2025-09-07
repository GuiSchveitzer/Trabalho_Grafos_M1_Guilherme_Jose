"""
OPERAÇÕES BÁSICAS PARA MANIPULAÇÃO DE GRAFOS

Este módulo é o NÚCLEO do sistema de manipulação de grafos:
1. Implementa todas as operações CRUD (Create, Read, Update, Delete)
2. Gerencia posicionamento dos vértices para visualização
3. Mantém contadores para IDs únicos
4. Interface unificada para grafos dirigidos e não dirigidos

CLASSES PRINCIPAIS:
- OperacoesGrafo: Coordena todas as operações com grafos

RESPONSABILIDADES:
- Inserção e remoção de vértices e arestas
- Controle de posicionamento visual
- Geração automática de identificadores
- Validação de operações
"""

import numpy as np  # Biblioteca para operações matemáticas e geração de números aleatórios
from grafo import Grafo  # Importa classe Grafo que implementa estrutura de dados do grafo

class OperacoesGrafo:
    """
    CLASSE PRINCIPAL DE OPERAÇÕES COM GRAFOS
    
    Esta classe serve como interface de alto nível para:
    1. Manipulação de vértices e arestas
    2. Controle de posicionamento visual
    3. Geração automática de IDs
    4. Operações específicas para cada tipo de grafo
    
    ATRIBUTOS PRINCIPAIS:
    - grafo: Instância da estrutura de dados Grafo
    - posicoes: Dicionário com coordenadas (x,y) de cada vértice
    - contadores: Para gerar IDs únicos automaticamente
    """
    
    def __init__(self, dirigido=False):
        """
        INICIALIZAÇÃO DO SISTEMA DE OPERAÇÕES
        
        Args:
            dirigido (bool): Se True cria grafo dirigido, senão não dirigido
            
        CONFIGURAÇÕES INICIAIS:
        1. Cria instância do grafo base
        2. Inicializa sistema de posições
        3. Zera contadores de IDs
        """
        self.grafo = Grafo(dirigido=dirigido)  # Cria instância da estrutura de dados do grafo (dirigido ou não dirigido)
        self.posicoes = {}                     # Dicionário que mapeia vértices para suas coordenadas (x,y) na visualização
        
        # CONTADORES PARA IDs ÚNICOS
        # Essenciais para evitar conflitos de identificação
        self.contador_vertices = 1  # Contador para gerar IDs únicos de vértices (V1, V2, V3...)
        self.contador_arestas = 1  # Contador para gerar IDs únicos de arestas (A1, A2, A3...)

    def gerar_posicao_aleatoria(self):
        """
        GERAÇÃO DE POSIÇÃO ALEATÓRIA PARA NOVOS VÉRTICES
        
        Cria coordenadas dentro dos limites da visualização:
        - X: entre -4 e 4 (largura da tela)
        - Y: entre -3 e 3 (altura da tela)
        
        Returns:
            tuple: (x, y) coordenadas aleatórias
            
        IMPORTANTE: Limites baseados na configuração visual do sistema
        """
        x = np.random.uniform(-4, 4)  # Gera coordenada X aleatória dentro dos limites horizontais da visualização
        y = np.random.uniform(-3, 3)  # Gera coordenada Y aleatória dentro dos limites verticais da visualização
        return (x, y)  # Retorna tupla com as coordenadas geradas

    def inserir_vertice(self, rotulo=None):
        """
        INSERÇÃO DE VÉRTICE NO GRAFO
        
        Operação fundamental que:
        1. Cria o vértice na estrutura de dados
        2. Atribui posição visual
        3. Gera ID automático se necessário
        4. Atualiza contadores
        
        Args:
            rotulo (str, optional): Nome do vértice. Se None, gera automaticamente.
            
        Returns:
            bool: True se inserido com sucesso, False caso contrário.
            
        PROCESSO:
        1. Gera rótulo automático se não fornecido (V1, V2, V3...)
        2. Verifica se vértice já existe (evita duplicatas)
        3. Adiciona à estrutura de dados
        4. Atribui posição visual aleatória
        5. Atualiza contador para próximos vértices
        """
        # GERAÇÃO AUTOMÁTICA DE RÓTULO
        if rotulo is None:  # Se não foi fornecido um rótulo específico
            rotulo = f"V{self.contador_vertices}"  # Gera rótulo automático (V1, V2, V3...)
            self.contador_vertices += 1  # Incrementa contador para próximo vértice
        
        # VALIDAÇÃO: Impede vértices duplicados
        if rotulo in self.grafo.vertices:  # Verifica se vértice já existe no grafo
            return False  # Retorna False indicando falha na inserção
            
        # CRIAÇÃO DO VÉRTICE
        self.grafo.adicionar_vertice(rotulo)                    # Adiciona vértice à estrutura de dados do grafo
        self.posicoes[rotulo] = self.gerar_posicao_aleatoria()  # Atribui posição aleatória para visualização
        return True  # Retorna True indicando sucesso na inserção

    def inserir_aresta(self, v, w, peso=1, id_aresta=None):
        """
        INSERÇÃO DE ARESTA/ARCO ENTRE VÉRTICES
        
        Operação crucial que conecta vértices:
        1. Valida existência dos vértices
        2. Gera ID único para a aresta
        3. Adiciona conexão na estrutura de dados
        4. Atualiza contadores
        
        Args:
            v (str): Vértice origem
            w (str): Vértice destino
            peso (float, optional): Peso da aresta. Default é 1.
            id_aresta (str, optional): Identificador da aresta. Se None, gera automaticamente.
            
        Returns:
            bool: True se inserida com sucesso, False caso contrário.
        """
        if v not in self.grafo.vertices or w not in self.grafo.vertices:
            return False

        # Verifica se já existe uma aresta entre esses vértices
        existe, id_existente = self.aresta_existe_entre_vertices(v, w)
        if existe:
            return False
        
        if id_aresta is None:
            id_aresta = f"A{self.contador_arestas}"
            self.contador_arestas += 1
        
        if id_aresta in self.grafo.arestas:
            return False
            
        self.grafo.adicionar_aresta(v, w, peso, id_aresta)
        return True

    def remover_vertice(self, v):
        """
        Remove o vértice v e todas as suas ligações.
        
        Args:
            v (str): Nome do vértice a ser removido
            
        Returns:
            bool: True se removido com sucesso, False caso contrário.
        """
        if v not in self.grafo.vertices:
            return False
            
        self.grafo.remover_vertice(v)
        if v in self.posicoes:
            del self.posicoes[v]
        return True

    def remover_aresta(self, id_aresta):
        """
        Remove a ligação (aresta/arco) pelo seu identificador.
        
        Args:
            id_aresta (str): Identificador da aresta a ser removida
            
        Returns:
            bool: True se removida com sucesso, False caso contrário.
        """
        if id_aresta not in self.grafo.arestas:
            return False
            
        self.grafo.remover_aresta(id_aresta)
        return True

    def limpar_grafo(self):
        """
        Remove todos os vértices e arestas do grafo.
        """
        dirigido_atual = self.grafo.dirigido
        self.grafo = Grafo(dirigido=dirigido_atual)
        self.posicoes = {}
        self.contador_vertices = 1
        self.contador_arestas = 1

    def obter_informacoes(self):
        """
        Retorna informações detalhadas sobre o grafo.
        
        Returns:
            str: String formatada com informações do grafo
        """
        info = str(self.grafo)
        info += f"\nLista de Adjacência:\n"
        for v in sorted(self.grafo.vertices):
            vizinhos = self.grafo.vizinhos(v)
            info += f"  {v}: {vizinhos}\n"
        return info

    def obter_vertices_disponiveis(self):
        """
        Retorna lista ordenada de vértices disponíveis.
        
        Returns:
            list: Lista de vértices ordenada
        """
        return sorted(list(self.grafo.vertices))

    def obter_arestas_disponiveis(self):
        """
        Retorna lista de informações das arestas disponíveis.
        
        Returns:
            list: Lista de strings com informações das arestas
        """
        arestas_info = []
        for id_aresta in self.grafo.arestas.keys():
            v, w, peso = self.grafo.arestas[id_aresta]
            arestas_info.append(f"{id_aresta}: {v} <-> {w} (peso: {peso})")
        return arestas_info

    def existe_vertice(self, vertice):
        """
        Verifica se um vértice existe no grafo.
        
        Args:
            vertice (str): Nome do vértice
            
        Returns:
            bool: True se existe, False caso contrário
        """
        return vertice in self.grafo.vertices

    def existe_aresta(self, id_aresta):
        """
        Verifica se uma aresta existe no grafo.
        
        Args:
            id_aresta (str): Identificador da aresta
            
        Returns:
            bool: True se existe, False caso contrário
        """
        return id_aresta in self.grafo.arestas

    def contar_vertices(self):
        """Retorna o número de vértices no grafo"""
        return len(self.grafo.vertices)

    def contar_arestas(self):
        """Retorna o número de arestas no grafo"""
        return len(self.grafo.arestas)

    def esta_vazio(self):
        """Verifica se o grafo está vazio (sem vértices)"""
        return len(self.grafo.vertices) == 0

    def limpar_grafo(self):
        """
        Limpa todo o grafo, removendo todos os vértices e arestas,
        mas mantendo o tipo (dirigido ou não dirigido).
        """
        dirigido = self.grafo.dirigido
        self.grafo = Grafo(dirigido=dirigido)
        self.posicoes = {}
        self.contador_vertices = 1
        self.contador_arestas = 1

    def aresta_existe_entre_vertices(self, v1, v2):
        """
        Verifica se já existe uma aresta entre dois vértices.
        
        Args:
            v1 (str): Primeiro vértice
            v2 (str): Segundo vértice
            
        Returns:
            tuple: (bool, str) - (True/False se existe, ID da aresta se existir)
        """
        for id_aresta, (v, w, peso) in self.grafo.arestas.items():
            # Para grafos não dirigidos, A-B é igual a B-A
            if not self.grafo.dirigido:
                if (v == v1 and w == v2) or (v == v2 and w == v1):
                    return True, id_aresta
            else:
                # Para grafos dirigidos, só A->B
                if v == v1 and w == v2:
                    return True, id_aresta
        return False, None
