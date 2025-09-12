import numpy as np
from grafo import Grafo

class OperacoesGrafo:
    def __init__(self, dirigido=False):
        '''Inicializa o sistema de operações.'''
        self.grafo = Grafo(dirigido=dirigido)
        self.posicoes = {}
        
        self.contador_vertices = 1
        self.contador_arestas = 1

    def gerar_posicao_aleatoria(self):
        '''Gera coordenadas aleatórias dentro dos limites da visualização.'''
        x = np.random.uniform(-4, 4)
        y = np.random.uniform(-3, 3)
        return (x, y)

    def inserir_vertice(self, rotulo=None):
        '''Insere um vértice no grafo.'''
        if rotulo is None:
            rotulo = f"V{self.contador_vertices}"
            self.contador_vertices += 1
        
        if rotulo in self.grafo.vertices:
            return False
            
        self.grafo.adicionar_vertice(rotulo)
        self.posicoes[rotulo] = self.gerar_posicao_aleatoria()
        return True

    def inserir_aresta(self, v, w, peso=1, id_aresta=None):
        '''Insere uma aresta no grafo.'''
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
        if v not in self.grafo.vertices:
            return False
            
        self.grafo.remover_vertice(v)
        if v in self.posicoes:
            del self.posicoes[v]
        return True

    def remover_aresta(self, id_aresta):
        if id_aresta not in self.grafo.arestas:
            return False
            
        self.grafo.remover_aresta(id_aresta)
        return True

    def contar_vertices(self):
        return len(self.grafo.vertices)

    def contar_arestas(self):
        return len(self.grafo.arestas)

    def limpar_grafo(self):
        dirigido = self.grafo.dirigido
        self.grafo = Grafo(dirigido=dirigido)
        self.posicoes = {}
        self.contador_vertices = 1
        self.contador_arestas = 1

    def aresta_existe_entre_vertices(self, v1, v2):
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
    
    def adicionar_vertice_com_posicao(self, nome_vertice):
        '''Adiciona vértice com validação'''
        if not nome_vertice or not nome_vertice.strip():
            return False, "Nome do vértice não pode estar vazio!"
        
        nome_vertice = nome_vertice.strip()
        
        if nome_vertice in self.grafo.vertices:
            return False, f"Vértice '{nome_vertice}' já existe!"
        
        # Adiciona o vértice
        sucesso = self.inserir_vertice(nome_vertice)
        if not sucesso:
            return False, f"Erro ao inserir vértice '{nome_vertice}'!"
        
        # Posicionamento aleatório em área visível
        x = np.random.uniform(-3, 3)
        y = np.random.uniform(-2, 2)
        self.posicoes[nome_vertice] = (x, y)
        
        return True, f"Vértice '{nome_vertice}' adicionado com sucesso!"

    def adicionar_aresta_com_validacao(self, origem, destino, peso):
        '''Adiciona aresta com validação completa.'''
        # Validações básicas
        if not origem or not destino:
            return False, "Origem e destino são obrigatórios!"
        
        origem = origem.strip()
        destino = destino.strip()
        
        if origem not in self.grafo.vertices:
            return False, f"Vértice de origem '{origem}' não existe!"
        
        if destino not in self.grafo.vertices:
            return False, f"Vértice de destino '{destino}' não existe!"
        
        if origem == destino:
            return False, "Origem e destino não podem ser iguais!"
        
        # Verifica se aresta já existe
        existe, _ = self.aresta_existe_entre_vertices(origem, destino)
        if existe:
            tipo_aresta = "arco" if self.grafo.dirigido else "aresta"
            return False, f"{tipo_aresta.title()} entre '{origem}' e '{destino}' já existe!"
        
        # Valida peso
        try:
            peso = int(peso)
        except (ValueError, TypeError):
            return False, "Peso deve ser um número inteiro!"
        
        # Adiciona a aresta
        sucesso = self.inserir_aresta(origem, destino, peso)
        if not sucesso:
            return False, f"Erro ao inserir aresta entre '{origem}' e '{destino}'!"
        
        tipo_aresta = "arco" if self.grafo.dirigido else "aresta"
        return True, f"{tipo_aresta.title()} {origem} → {destino} (peso {peso}) adicionada com sucesso!"

    def remover_vertice_com_validacao(self, nome_vertice):
        '''Remove vértice com validação.'''
        if not nome_vertice or not nome_vertice.strip():
            return False, "Nome do vértice não pode estar vazio!"
        
        nome_vertice = nome_vertice.strip()
        
        if nome_vertice not in self.grafo.vertices:
            return False, f"Vértice '{nome_vertice}' não existe!"
        
        # Conta arestas conectadas antes de remover
        arestas_conectadas = 0
        for v, w, _ in self.grafo.arestas.values():
            if v == nome_vertice or w == nome_vertice:
                arestas_conectadas += 1
        
        sucesso = self.remover_vertice(nome_vertice)
        if not sucesso:
            return False, f"Erro ao remover vértice '{nome_vertice}'!"
        
        mensagem = f"Vértice '{nome_vertice}' removido com sucesso!"
        if arestas_conectadas > 0:
            tipo_aresta = "arcos" if self.grafo.dirigido else "arestas"
            mensagem += f" ({arestas_conectadas} {tipo_aresta} conectadas também foram removidas)"
        
        return True, mensagem

    def remover_aresta_com_validacao(self, id_aresta):
        '''Remove aresta com validação.'''
        if not id_aresta or not id_aresta.strip():
            return False, "ID da aresta não pode estar vazio!", {}
        
        id_aresta = id_aresta.strip()
        
        if id_aresta not in self.grafo.arestas:
            return False, f"Aresta '{id_aresta}' não existe!", {}
        
        # Guarda informações da aresta antes de remover
        origem, destino, peso = self.grafo.arestas[id_aresta]
        info_aresta = {
            'id': id_aresta,
            'origem': origem,
            'destino': destino,
            'peso': peso
        }
        
        sucesso = self.remover_aresta(id_aresta)
        if not sucesso:
            return False, f"Erro ao remover aresta '{id_aresta}'!", {}
        
        tipo_aresta = "arco" if self.grafo.dirigido else "aresta"
        mensagem = f"{tipo_aresta.title()} '{id_aresta}' ({origem} → {destino}) removida com sucesso!"
        
        return True, mensagem, info_aresta

    def limpar_grafo_completo(self):
        '''Limpa todo o grafo com estatísticas.'''
        vertices_removidos = len(self.grafo.vertices)
        arestas_removidas = len(self.grafo.arestas)
        
        if vertices_removidos == 0:
            return False, "O grafo já está vazio!"
        
        self.limpar_grafo()
        
        tipo_aresta = "arcos" if self.grafo.dirigido else "arestas"
        mensagem = f"Grafo limpo com sucesso! Removidos: {vertices_removidos} vértices e {arestas_removidas} {tipo_aresta}"
        
        return True, mensagem

    def obter_lista_vertices_ordenada(self):
        '''Retorna lista ordenada de vértices.'''
        return sorted(list(self.grafo.vertices))

    def obter_lista_arestas_formatada(self):
        '''Retorna lista formatada de arestas para exibição.'''
        arestas_info = []
        for id_aresta, (origem, destino, peso) in self.grafo.arestas.items():
            if self.grafo.dirigido:
                arestas_info.append(f"{id_aresta}: {origem} → {destino} (peso: {peso})")
            else:
                arestas_info.append(f"{id_aresta}: {origem} ↔ {destino} (peso: {peso})")
        return arestas_info

    def obter_informacoes_completas(self):
        '''Retorna informações completas do grafo para exibição.'''
        tipo_grafo = "Dirigido" if self.grafo.dirigido else "Não Dirigido"
        tipo_aresta = "Arcos" if self.grafo.dirigido else "Arestas"
        
        info = f"INFORMAÇÕES DO GRAFO {tipo_grafo.upper()}:\n\n"
        info += f"Vértices: {len(self.grafo.vertices)}\n"
        info += f"{tipo_aresta}: {len(self.grafo.arestas)}\n\n"
        
        info += f"Lista de Vértices:\n"
        if self.grafo.vertices:
            info += f"{', '.join(sorted(self.grafo.vertices))}\n\n"
        else:
            info += "Nenhum vértice\n\n"
        
        info += f"Lista de {tipo_aresta}:\n"
        if self.grafo.arestas:
            for linha in self.obter_lista_arestas_formatada():
                info += f"• {linha}\n"
        else:
            info += f"Nenhum {tipo_aresta.lower()}\n"
        
        return info
