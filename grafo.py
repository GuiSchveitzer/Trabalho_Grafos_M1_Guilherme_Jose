"""
ESTRUTURA DE DADOS FUNDAMENTAL: CLASSE GRAFO

Este módulo implementa a estrutura de dados base do sistema:
1. Representação eficiente usando listas de adjacência
2. Suporte nativo para grafos dirigidos e não dirigidos
3. Armazenamento de pesos nas arestas
4. Identificadores únicos para cada aresta

CARACTERÍSTICAS TÉCNICAS:
- Complexidade O(1) para inserção de vértices
- Complexidade O(V) para inserção de arestas (verificação de duplicatas)
- Memória otimizada com listas de adjacência
- Flexibilidade para algoritmos diversos

JUSTIFICATIVA DA ESCOLHA:
Lista de adjacência foi escolhida por ser mais eficiente em memória
para grafos esparsos (poucos arcos/arestas relativos aos vértices).
"""

class Grafo:  # Classe que implementa a estrutura de dados fundamental do grafo
    """
    CLASSE BASE: ESTRUTURA DE DADOS GRAFO
    
    Implementa a representação fundamental de grafos usando:
    1. Lista de adjacência para conexões eficientes
    2. Conjunto para vértices (busca O(1))
    3. Dicionários para arestas com pesos
    4. Suporte nativo para direcionamento
    
    ESTRUTURAS DE DADOS INTERNAS:
    - vertices: Set com todos os vértices (busca rápida)
    - adjacencia: Dict {vertice -> [(vizinho, peso, id_aresta), ...]}
    - arestas: Dict {id_aresta -> (origem, destino, peso)}
    - dirigido: Flag que define o comportamento do grafo
    """
    
    def __init__(self, dirigido=False):  # Método construtor da classe Grafo
        """
        INICIALIZAÇÃO DA ESTRUTURA DE GRAFO
        
        Args:
            dirigido (bool): Define o tipo de grafo
                - True: Grafo dirigido (setas unidirecionais)  
                - False: Grafo não dirigido (arestas bidirecionais)
                
        ESTRUTURAS CRIADAS:
        - vertices: Conjunto vazio para vértices únicos
        - adjacencia: Dicionário para listas de vizinhos
        - arestas: Dicionário para controle de arestas
        """
        self.dirigido = dirigido  # Define se o grafo é dirigido (True) ou não dirigido (False)
        
        # ESTRUTURAS DE DADOS PRINCIPAIS
        self.vertices = set()     # Conjunto que armazena todos os vértices do grafo (busca O(1))
        self.adjacencia = {}      # Dicionário que mapeia cada vértice para lista de seus vizinhos
        self.arestas = {}         # Dicionário que mapeia ID da aresta para (origem, destino, peso)

    def adicionar_vertice(self, rotulo):  # Método para adicionar vértice ao grafo
        """
        ADIÇÃO DE VÉRTICE À ESTRUTURA
        
        Operação fundamental que:
        1. Adiciona vértice ao conjunto principal
        2. Inicializa lista de adjacência vazia
        3. Mantém integridade da estrutura
        
        Args:
            rotulo (str): Identificador único do vértice
            
        COMPLEXIDADE: O(1) - operação de conjunto
        """
        self.vertices.add(rotulo)              # Adiciona vértice ao conjunto de vértices do grafo
        if rotulo not in self.adjacencia:     # Verifica se vértice ainda não tem lista de adjacência
            self.adjacencia[rotulo] = []       # Inicializa lista vazia de vizinhos para o novo vértice

    def adicionar_aresta(self, v, w, peso=1, id_aresta=None):
        """
        ADIÇÃO DE ARESTA/ARCO ENTRE VÉRTICES
        
        Operação complexa que gerencia:
        1. Geração automática de IDs únicos
        2. Adição automática de vértices se necessário
        3. Criação de conexões bidirecionais (se não dirigido)
        4. Armazenamento de pesos
        
        Args:
            v (str): Vértice origem
            w (str): Vértice destino  
            peso (float): Peso da conexão
            id_aresta (str): ID personalizado (opcional)
            
        ALGORITMO:
        1. Gera ID único se não fornecido
        2. Garante que ambos vértices existam
        3. Adiciona conexão v -> w
        4. Se não dirigido, adiciona w -> v também
        5. Registra aresta no dicionário principal
        """
        # GERAÇÃO DE ID ÚNICO PARA A ARESTA
        if id_aresta is None:
            # Para dirigido: "A-B", para não dirigido: ordem alfabética "A-B"
            id_aresta = f"{v}-{w}" if self.dirigido else f"{min(v, w)}-{max(v, w)}"
            
        # GARANTIA DE EXISTÊNCIA DOS VÉRTICES
        self.adicionar_vertice(v)  # Cria se não existir
        self.adicionar_vertice(w)  # Cria se não existir
        
        # ADIÇÃO DA CONEXÃO PRINCIPAL (v -> w)
        self.adjacencia[v].append((w, peso, id_aresta))
        
        # CONEXÃO REVERSA PARA GRAFOS NÃO DIRIGIDOS
        if not self.dirigido:
            self.adjacencia[w].append((v, peso, id_aresta))
            
        # REGISTRO DA ARESTA NO DICIONÁRIO PRINCIPAL
        self.arestas[id_aresta] = (v, w, peso)

    def remover_vertice(self, v):
        """
        Remove o vértice v e todas as suas ligações.
        """
        if v not in self.vertices:
            return
        # Remove todas as arestas/arcos incidentes
        arestas_para_remover = []
        for id_aresta, (a, b, _) in self.arestas.items():
            if a == v or b == v:
                arestas_para_remover.append(id_aresta)
        for id_aresta in arestas_para_remover:
            self.remover_aresta(id_aresta)
        # Remove o vértice
        self.vertices.discard(v)
        if v in self.adjacencia:
            del self.adjacencia[v]
        # Remove v das listas de adjacência dos outros vértices
        for vizinhos in self.adjacencia.values():
            vizinhos[:] = [t for t in vizinhos if t[0] != v]

    def remover_aresta(self, id_aresta):
        """
        Remove a ligação (aresta/arco) pelo seu identificador.
        """
        if id_aresta not in self.arestas:
            return
        v, w, _ = self.arestas[id_aresta]
        # Remove das listas de adjacência
        self.adjacencia[v] = [t for t in self.adjacencia[v] if t[2] != id_aresta]
        if not self.dirigido:
            self.adjacencia[w] = [t for t in self.adjacencia[w] if t[2] != id_aresta]
        del self.arestas[id_aresta]

    def vizinhos(self, v):
        return [viz for viz, _, _ in self.adjacencia.get(v, [])]

    def get_arestas(self):
        return list(self.arestas.values())

    def __str__(self):
        tipo = "Dirigido" if self.dirigido else "Não dirigido"
        s = f"Grafo {tipo}\n"
        s += f"Vértices: {sorted(self.vertices)}\n"
        s += "Arestas:\n"
        for id_aresta, (v, w, peso) in self.arestas.items():
            s += f"  {id_aresta}: {v} -> {w} (peso={peso})\n"
        return s
