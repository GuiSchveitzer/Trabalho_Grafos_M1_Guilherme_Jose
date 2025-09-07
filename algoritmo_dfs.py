"""
Algoritmo de Busca em Profundidade (DFS - Depth-First Search)
Implementação baseada no procedimento BP(v) fornecido pelo usuário.
"""

import matplotlib.pyplot as plt  # Biblioteca para criação de gráficos e visualizações
import networkx as nx  # Biblioteca para manipulação e análise de grafos
from collections import deque  # Estrutura de dados deque (não usada neste arquivo, mas importada)

class AlgoritmoDFS:  # Classe que implementa o algoritmo de Busca em Profundidade
    def __init__(self, operacoes):  # Método construtor da classe DFS
        """
        Inicializa o algoritmo DFS
        
        Args:
            operacoes (OperacoesGrafo): Instância das operações do grafo
        """
        self.operacoes = operacoes  # Armazena referência para as operações do grafo
        self.arvore_dfs = None  # Armazena as arestas da árvore DFS resultante
        self.ordem_visitacao = None  # Armazena a ordem de visitação dos vértices
        self.historico = []  # Lista que armazena o histórico detalhado da execução
        
        # Estado interno do algoritmo
        self.vertices_marcados = set()  # Conjunto de vértices já visitados/marcados
        self.arestas_exploradas = set()  # Conjunto de arestas já exploradas
        self.arestas_arvore = []  # Lista de arestas que fazem parte da árvore DFS
        self.historico_visitacao = []  # Lista com histórico da ordem de visitação

    def executar_dfs(self, vertice_inicial=None, modo_silencioso=False):
        """
        Executa o algoritmo de Busca em Profundidade (DFS)
        
        Args:
            vertice_inicial (str, optional): Vértice inicial. Se None, usa o primeiro vértice
            modo_silencioso (bool): Se True, não imprime mensagens no console
            
        Returns:
            tuple: (arestas_da_arvore, ordem_visitacao, historico_completo)
        """
        if not self.operacoes.grafo.vertices:  # Verifica se o grafo possui vértices
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível mensagem de erro
            return [], [], []  # Retorna listas vazias indicando que não há resultado
        
        # Seleciona vértice inicial
        if vertice_inicial is None:  # Se nenhum vértice inicial foi especificado
            vertice_inicial = sorted(list(self.operacoes.grafo.vertices))[0]  # Escolhe o primeiro vértice em ordem alfabética
        elif vertice_inicial not in self.operacoes.grafo.vertices:  # Se o vértice especificado não existe no grafo
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível mensagem de erro
            return [], [], []  # Retorna listas vazias indicando falha na execução
        
        # Inicializa estruturas
        self.vertices_marcados = set()  # Limpa conjunto de vértices marcados
        self.arestas_exploradas = set()  # Limpa conjunto de arestas exploradas
        self.arestas_arvore = []  # Limpa lista de arestas da árvore
        self.historico_visitacao = []  # Limpa histórico de visitação
        self.historico = []  # Limpa histórico detalhado
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão de início
        
        self._adicionar_historico(f"Busca em Profundidade (DFS) iniciada do vértice '{vertice_inicial}'")  # Registra início no histórico
        self._adicionar_historico("=" * 50)  # Linha de separação
        
        # Executa DFS recursivo
        self._dfs_recursivo(vertice_inicial, modo_silencioso)  # Chama método recursivo principal
        
        # Verifica se todos os vértices foram visitados (conectividade)
        vertices_nao_visitados = set(self.operacoes.grafo.vertices) - self.vertices_marcados  # Calcula vértices não visitados
        if vertices_nao_visitados:  # Se existem vértices não visitados
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível impressão
            self._adicionar_historico(f"Vértices não alcançados: {sorted(vertices_nao_visitados)}")  # Registra vértices não alcançados
        
        # Salva resultados
        self.arvore_dfs = self.arestas_arvore.copy()  # Copia arestas da árvore para resultado final
        self.ordem_visitacao = self.historico_visitacao.copy()  # Copia ordem de visitação para resultado final
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão de conclusão
        
        self._adicionar_historico("=" * 50)  # Linha de separação
        self._adicionar_historico(f"DFS concluída - {len(self.arestas_arvore)} arestas na árvore")  # Registra conclusão com quantidade de arestas
        self._adicionar_historico(f"Ordem final: {' → '.join(self.ordem_visitacao)}")  # Registra ordem final de visitação
        
        return self.arestas_arvore, self.ordem_visitacao, self.historico  # Retorna resultados: árvore, ordem de visitação e histórico

    def _dfs_recursivo(self, v, modo_silencioso=False):
        """
        Implementação recursiva do DFS seguindo o procedimento BP(v)
        
        Args:
            v (str): Vértice atual
            modo_silencioso (bool): Se True, não imprime no console
        """
        # Procedimento BP(v): marcar v
        self.vertices_marcados.add(v)  # Marca o vértice atual como visitado
        self.historico_visitacao.append(v)  # Adiciona vértice à ordem de visitação
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão
        
        self._adicionar_historico(f"BP({v}): Vértice '{v}' marcado")  # Registra marcação do vértice
        self._adicionar_historico(f"   Vertices marcados até agora: {sorted(self.vertices_marcados)}")  # Registra estado atual dos vértices marcados
        
        # Obtém vizinhos ordenados para garantir ordem consistente
        vizinhos = sorted(self.operacoes.grafo.vizinhos(v))  # Busca vizinhos e ordena alfabeticamente
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão
        
        self._adicionar_historico(f"   T({v}) = {vizinhos}")  # Registra conjunto de vizinhos
        
        # ENQUANTO existir w ∈ T(v) FACA
        for w in vizinhos:  # Para cada vizinho do vértice atual
            aresta_tuple = tuple(sorted([v, w]))  # Cria tupla ordenada para controle de arestas (evita duplicatas)
            
            # SE w é não marcado ENTAO
            if w not in self.vertices_marcados:  # Se o vizinho ainda não foi visitado
                if not modo_silencioso:  # Se não está em modo silencioso
                    pass  # Placeholder para possível impressão
                
                self._adicionar_historico(f"   → {w} não marcado")  # Registra que vizinho não foi marcado
                self._adicionar_historico(f"   → Explorando aresta ({v},{w})")  # Registra exploração da aresta
                
                # explorar (v,w)
                self.arestas_exploradas.add(aresta_tuple)  # Marca aresta como explorada
                aresta_id = self._encontrar_aresta_entre(v, w)  # Busca ID da aresta
                self.arestas_arvore.append((v, w, aresta_id))  # Adiciona aresta à árvore DFS
                
                if not modo_silencioso:  # Se não está em modo silencioso
                    pass  # Placeholder para possível impressão
                
                self._adicionar_historico(f"   Aresta ({v},{w}) explorada e adicionada à árvore")  # Registra adição à árvore
                
                # marcar w (será feito na recursão)
                # BP(w)
                if not modo_silencioso:  # Se não está em modo silencioso
                    pass  # Placeholder para possível impressão
                
                self._adicionar_historico(f"   Chamada recursiva: BP({w})")  # Registra chamada recursiva
                self._dfs_recursivo(w, modo_silencioso)  # Chama recursivamente DFS para o vizinho
                
                if not modo_silencioso:  # Se não está em modo silencioso
                    pass  # Placeholder para possível impressão
                
                self._adicionar_historico(f"   Retorno de BP({w}) para BP({v})")  # Registra retorno da recursão
                
            # SENAO
            else:  # Se o vizinho já foi marcado
                # SE (v,w) não explorada ENTAO
                if aresta_tuple not in self.arestas_exploradas:  # Se a aresta ainda não foi explorada
                    if not modo_silencioso:  # Se não está em modo silencioso
                        pass  # Placeholder para possível impressão
                    
                    self._adicionar_historico(f"   → {w} já marcado")  # Registra que vizinho já foi marcado
                    self._adicionar_historico(f"   → Explorando aresta ({v},{w}) - aresta de retorno")  # Registra como aresta de retorno
                    
                    # explorar (v,w)
                    self.arestas_exploradas.add(aresta_tuple)  # Marca aresta como explorada
                    
                    if not modo_silencioso:  # Se não está em modo silencioso
                        pass  # Placeholder para possível impressão
                    
                    self._adicionar_historico(f"   Aresta ({v},{w}) explorada como aresta de retorno")  # Registra como aresta de retorno
                # FIMSE
                else:  # Se a aresta já foi explorada
                    if not modo_silencioso:  # Se não está em modo silencioso
                        pass  # Placeholder para possível impressão
                    
                    self._adicionar_historico(f"   → Aresta ({v},{w}) já explorada anteriormente")  # Registra que aresta já foi explorada
            # FIME
        # FIMENQUANTO
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão
        
        self._adicionar_historico(f"BP({v}) finalizado")  # Registra finalização do processamento do vértice

    def _adicionar_historico(self, mensagem):  # Método privado para adicionar mensagens ao histórico
        """Adiciona mensagem ao histórico do algoritmo"""
        self.historico.append(mensagem)  # Adiciona mensagem à lista de histórico

    def _encontrar_aresta_entre(self, v, w):  # Método privado para encontrar ID da aresta entre dois vértices
        """Encontra o ID da aresta entre dois vértices"""
        for id_aresta, (a, b, peso) in self.operacoes.grafo.arestas.items():  # Para cada aresta no grafo
            if (a == v and b == w) or (a == w and b == v):  # Se a aresta conecta os dois vértices
                return id_aresta  # Retorna o ID da aresta
        return None  # Retorna None se não encontrou a aresta

    def visualizar_arvore_dfs(self):  # Método para visualizar a árvore DFS
        """
        Visualiza a árvore DFS em uma janela separada
        """
        if not self.arvore_dfs:  # Se não há árvore DFS para visualizar
            return  # Sai do método sem fazer nada
        
        pass  # Placeholder (comentário original do código)
        
        # Cria novo grafo NetworkX apenas com a árvore DFS
        G = nx.Graph()  # Cria novo grafo vazio
        
        # Adiciona todos os vértices
        for v in self.operacoes.grafo.vertices:  # Para cada vértice do grafo original
            G.add_node(v)  # Adiciona vértice ao novo grafo
        
        # Adiciona apenas as arestas da árvore DFS
        for v, w in self.arvore_dfs:  # Para cada aresta da árvore DFS
            G.add_edge(v, w)  # Adiciona aresta ao novo grafo
        
        # Cria figura para visualização
        fig, ax = plt.subplots(figsize=(12, 8))  # Cria figura com tamanho específico
        fig.suptitle('Árvore de Busca em Profundidade (DFS)', fontsize=16, fontweight='bold')  # Define título principal
        
        # Usa as posições originais do grafo
        pos = {}  # Dicionário para armazenar posições dos vértices
        for v in G.nodes():  # Para cada vértice no novo grafo
            if v in self.operacoes.posicoes:  # Se vértice tem posição definida
                pos[v] = self.operacoes.posicoes[v]  # Usa posição original
            else:  # Se não tem posição definida
                pos[v] = (0, 0)  # Define posição padrão na origem
        
        # Desenha a árvore
        nx.draw_networkx_edges(G, pos, edge_color='red', width=3, alpha=0.8, ax=ax)  # Desenha arestas em vermelho
        
        # Desenha os vértices
        for v in G.nodes():  # Para cada vértice no grafo
            x, y = pos[v]  # Obtém coordenadas do vértice
            
            # Cor baseada na ordem de visitação
            if v in self.ordem_visitacao:  # Se vértice foi visitado
                indice = self.ordem_visitacao.index(v)  # Obtém índice na ordem de visitação
                cor = plt.cm.Reds(0.3 + 0.7 * (indice / len(self.ordem_visitacao)))  # Calcula cor baseada na ordem
                tamanho = 800  # Tamanho para vértices visitados
            else:  # Se vértice não foi visitado
                cor = 'lightgray'  # Cor cinza claro
                tamanho = 600  # Tamanho menor para não visitados
            
            ax.scatter(x, y, s=tamanho, c=cor, edgecolors='black', linewidths=2, zorder=4)  # Desenha o vértice
            ax.text(x, y, str(v), ha='center', va='center', fontsize=12, fontweight='bold', zorder=5)  # Adiciona rótulo
        
        # Adiciona pesos nas arestas
        edge_labels = {}  # Dicionário para armazenar rótulos das arestas
        for v, w in self.arvore_dfs:  # Para cada aresta da árvore DFS
            aresta_id = self._encontrar_aresta_entre(v, w)  # Busca ID da aresta
            if aresta_id:  # Se encontrou a aresta
                peso = self.operacoes.grafo.arestas[aresta_id][2]  # Obtém peso da aresta
                edge_labels[(v, w)] = f'{peso}'  # Adiciona peso ao dicionário de rótulos
        
        nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=10, font_color='darkred', ax=ax)  # Desenha rótulos das arestas
        
        # Configurações da visualização
        ax.set_title(f'Ordem de visitação: {" → ".join(self.ordem_visitacao)}', fontsize=12, pad=20)  # Define título com ordem de visitação
        
        # Legenda
        from matplotlib.patches import Patch  # Importa classe para criar elementos da legenda
        legenda = [  # Lista com elementos da legenda
            Patch(facecolor='red', edgecolor='black', label='Arestas da Árvore DFS'),  # Patch vermelho para arestas da árvore
            Patch(facecolor='lightcoral', edgecolor='black', label='Vértices Visitados'),  # Patch coral para vértices visitados
            Patch(facecolor='lightgray', edgecolor='black', label='Vértices Não Visitados')  # Patch cinza para não visitados
        ]
        ax.legend(handles=legenda, loc='upper left', bbox_to_anchor=(0, 1), fontsize=10)  # Adiciona legenda no canto superior esquerdo
        
        ax.set_aspect('equal')  # Define proporção igual para eixos X e Y
        ax.axis('off')  # Remove eixos para melhor visualização
        ax.set_xlim(-5, 5)  # Define limite horizontal
        ax.set_ylim(-4, 4)  # Define limite vertical
        
        plt.tight_layout()  # Ajusta automaticamente o layout
        plt.show()  # Exibe a visualização

    def obter_historico_completo(self):  # Método para obter histórico completo
        """Retorna o histórico completo da execução do algoritmo"""
        return self.historico.copy()  # Retorna cópia do histórico para evitar modificações externas

    def obter_estatisticas(self):  # Método para obter estatísticas da execução
        """
        Retorna estatísticas da execução do DFS
        
        Returns:
            dict: Estatísticas do algoritmo
        """
        if not self.arvore_dfs:  # Se não há árvore DFS gerada
            return {"erro": "DFS não foi executado"}  # Retorna mensagem de erro
        
        return {  # Retorna dicionário com estatísticas
            "vertices_visitados": len(self.ordem_visitacao),  # Quantidade de vértices visitados
            "arestas_arvore": len(self.arvore_dfs),  # Quantidade de arestas na árvore
            "arestas_exploradas": len(self.arestas_exploradas),  # Quantidade total de arestas exploradas
            "ordem_visitacao": self.ordem_visitacao.copy(),  # Cópia da ordem de visitação
            "arvore_dfs": self.arvore_dfs.copy(),  # Cópia da árvore DFS
            "vertices_nao_visitados": list(set(self.operacoes.grafo.vertices) - set(self.ordem_visitacao))  # Lista de vértices não visitados
        }
