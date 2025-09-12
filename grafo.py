class Grafo:

    def __init__(self, dirigido=False):
        '''Inicializa o grafo.'''
        self.dirigido = dirigido
        self.vertices = set()
        self.adjacencia = {}
        self.arestas = {}

    def adicionar_vertice(self, rotulo):
        '''Adiciona um vértice ao grafo.'''
        self.vertices.add(rotulo)
        if rotulo not in self.adjacencia:
            self.adjacencia[rotulo] = []

    def adicionar_aresta(self, v, w, peso=1, id_aresta=None):
        '''Adiciona uma aresta entre dois vértices.'''
        if id_aresta is None:
            id_aresta = f"{v}-{w}" if self.dirigido else f"{min(v, w)}-{max(v, w)}"
            
        self.adicionar_vertice(v)
        self.adicionar_vertice(w)
        
        self.adjacencia[v].append((w, peso, id_aresta))
        
        if not self.dirigido:
            self.adjacencia[w].append((v, peso, id_aresta))
            
        self.arestas[id_aresta] = (v, w, peso)

    def remover_vertice(self, v):
        '''Remove um vértice e todas as arestas conectadas a ele.'''
        if v not in self.vertices:
            return
        
        arestas_para_remover = []
        for id_aresta, (a, b, _) in self.arestas.items():
            if a == v or b == v:
                arestas_para_remover.append(id_aresta)
        
        for id_aresta in arestas_para_remover:
            self.remover_aresta(id_aresta)
        
        self.vertices.discard(v)
        if v in self.adjacencia:
            del self.adjacencia[v]
        
        for vizinhos in self.adjacencia.values():
            vizinhos[:] = [t for t in vizinhos if t[0] != v]

    def remover_aresta(self, id_aresta):
        '''Remove uma aresta pelo seu ID.'''
        if id_aresta not in self.arestas:
            return
        
        v, w, _ = self.arestas[id_aresta]
        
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
