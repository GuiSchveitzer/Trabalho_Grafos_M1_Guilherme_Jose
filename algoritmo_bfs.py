"""
Implementação do algoritmo de Busca em Largura (BFS) para grafos.
"""

import matplotlib.pyplot as plt  # Biblioteca para criação de gráficos e visualizações
import matplotlib.patches as mpatches  # Módulo para criação de patches (elementos gráficos) no matplotlib
from collections import deque  # Estrutura de dados deque (fila dupla) para implementar a fila do BFS
import numpy as np  # Biblioteca para operações matemáticas e arrays

class AlgoritmoBFS:  # Classe que implementa o algoritmo de Busca em Largura
    def __init__(self, operacoes_grafo):  # Método construtor da classe BFS
        self.operacoes = operacoes_grafo  # Armazena referência para as operações do grafo
        self.arvore_bfs = []  # Lista que armazena as arestas da árvore BFS resultante
        self.arestas_exploradas = []  # Lista de todas as arestas exploradas durante a busca
        self.ordem_visitacao = []  # Lista com a ordem em que os vértices foram visitados
        self.historico = []  # Lista que armazena o histórico detalhado da execução do algoritmo
        self.vertice_inicial = None  # Vértice escolhido como ponto de partida da busca
        
    def executar_bfs(self, vertice_inicial=None, modo_silencioso=False):
        """
        Executa o algoritmo de Busca em Largura.
        
        Args:
            vertice_inicial: Vértice inicial (se None, escolhe o primeiro disponível)
            modo_silencioso: Se True, não imprime logs detalhados
            
        Returns:
            tupla: (arvore_bfs, ordem_visitacao, historico)
        """
        if not self.operacoes.grafo.vertices:  # Verifica se o grafo possui vértices
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Não executa nenhuma ação (placeholder para possível impressão)
            return [], [], []  # Retorna listas vazias indicando que não há resultado
            
        # Escolhe vértice inicial
        if vertice_inicial is None:  # Se nenhum vértice inicial foi especificado
            vertice_inicial = list(self.operacoes.grafo.vertices)[0]  # Escolhe o primeiro vértice disponível
        elif vertice_inicial not in self.operacoes.grafo.vertices:  # Se o vértice especificado não existe no grafo
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível mensagem de erro
            return [], [], []  # Retorna listas vazias indicando falha na execução
            
        self.vertice_inicial = vertice_inicial  # Armazena o vértice inicial escolhido
        
        # Inicializa estruturas
        self.arvore_bfs = []  # Limpa a lista de arestas da árvore BFS
        self.arestas_exploradas = []  # Limpa a lista de arestas exploradas
        self.ordem_visitacao = []  # Limpa a lista de ordem de visitação
        self.historico = []  # Limpa o histórico de execução
        
        # Estruturas para o algoritmo
        fila = deque([vertice_inicial])  # Cria fila FIFO (First In, First Out) com o vértice inicial
        vertices_marcados = {vertice_inicial}  # Conjunto de vértices já visitados (inicia com o vértice inicial)
        arestas_exploradas_set = set()  # Conjunto para controle rápido de arestas já exploradas
        
        # Marca vértice inicial
        self.ordem_visitacao.append(vertice_inicial)  # Adiciona vértice inicial à ordem de visitação
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão de início do algoritmo
        
        self._adicionar_historico(f"Iniciando BFS com vértice: {vertice_inicial}")  # Registra início no histórico
        self._adicionar_historico(f"Fila inicial: [{vertice_inicial}]")  # Registra estado inicial da fila
        self._adicionar_historico(f"Vértices marcados: {{{vertice_inicial}}}")  # Registra vértices marcados inicial
        
        passo = 1  # Contador para numerar os passos do algoritmo
        
        # Algoritmo BFS principal
        while fila:  # Continua enquanto houver vértices na fila para processar
            v = fila.popleft()  # Remove o primeiro vértice da fila (característica FIFO do BFS)
            
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível impressão do vértice sendo processado
            
            self._adicionar_historico(f"Passo {passo}: Processando vértice '{v}'")  # Registra qual vértice está sendo processado
            self._adicionar_historico(f"   Removido da fila: {v}")  # Registra remoção da fila
            self._adicionar_historico(f"   Fila restante: {list(fila)}")  # Registra estado atual da fila
            
            # Obtém vizinhos do vértice atual e ordena para garantir ordem correta
            vizinhos = sorted(self.operacoes.grafo.vizinhos(v))  # Busca todos os vizinhos e ordena alfabeticamente
            
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível impressão dos vizinhos
            
            self._adicionar_historico(f"   Vizinhos de '{v}': {vizinhos}")  # Registra os vizinhos encontrados
            
            for w in vizinhos:  # Para cada vizinho do vértice atual
                # Identifica a aresta entre v e w
                aresta_id = self._encontrar_aresta_entre(v, w)  # Busca o ID da aresta que conecta os dois vértices
                aresta_tuple = (v, w) if (v, w) not in arestas_exploradas_set else (w, v)  # Cria tupla para controle de arestas exploradas
                
                if w not in vertices_marcados:  # Se o vizinho ainda não foi visitado
                    # Vértice não marcado - adiciona à árvore
                    if not modo_silencioso:  # Se não está em modo silencioso
                        pass  # Placeholder para possível impressão
                    
                    self.arvore_bfs.append((v, w, aresta_id))  # Adiciona aresta à árvore BFS resultante
                    self.arestas_exploradas.append((v, w, aresta_id, "arvore"))  # Marca aresta como parte da árvore
                    
                    fila.append(w)  # Adiciona o vizinho não visitado à fila para processamento posterior
                    vertices_marcados.add(w)  # Marca o vizinho como visitado
                    self.ordem_visitacao.append(w)  # Adiciona à ordem de visitação
                    arestas_exploradas_set.add(aresta_tuple)  # Marca a aresta como explorada
                    
                    self._adicionar_historico(f"   Aresta ({v},{w}) adicionada à árvore")  # Registra adição à árvore
                    self._adicionar_historico(f"   '{w}' marcado e adicionado à fila")  # Registra marcação do vértice
                    self._adicionar_historico(f"   Fila agora: {list(fila)}")  # Registra novo estado da fila
                    
                elif aresta_tuple not in arestas_exploradas_set and (w, v) not in arestas_exploradas_set:  # Se a aresta ainda não foi explorada
                    # Aresta não explorada para vértice já marcado
                    if not modo_silencioso:  # Se não está em modo silencioso
                        pass  # Placeholder para possível impressão
                    
                    self.arestas_exploradas.append((v, w, aresta_id, "nao-arvore"))  # Marca como aresta explorada mas não da árvore
                    arestas_exploradas_set.add(aresta_tuple)  # Adiciona ao conjunto de arestas exploradas
                    
                    self._adicionar_historico(f"   Aresta ({v},{w}) explorada (não-árvore)")  # Registra que foi explorada mas não faz parte da árvore
            
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível impressão de fim de passo
            
            self._adicionar_historico(f"   Vértices marcados: {sorted(vertices_marcados)}")  # Registra todos os vértices marcados até agora
            self._adicionar_historico(f"   Fila final do passo: {list(fila)}")  # Registra estado final da fila neste passo
            self._adicionar_historico("")  # Adiciona linha em branco para separar passos
            
            passo += 1  # Incrementa contador de passos
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão de conclusão
        
        self._adicionar_historico("Busca em Largura concluída!")  # Registra conclusão do algoritmo
        self._adicionar_historico(f"Total de arestas na árvore: {len(self.arvore_bfs)}")  # Registra quantidade de arestas na árvore final
        self._adicionar_historico(f"Ordem de visitação: {' → '.join(self.ordem_visitacao)}")  # Registra ordem completa de visitação
        
        return self.arvore_bfs, self.ordem_visitacao, self.historico  # Retorna resultados: árvore BFS, ordem de visitação e histórico
    
    def _encontrar_aresta_entre(self, v1, v2):  # Método privado para encontrar a aresta entre dois vértices
        """Encontra o ID da aresta entre dois vértices"""
        for aresta_id, (v, w, peso) in self.operacoes.grafo.arestas.items():  # Para cada aresta no grafo
            if (v == v1 and w == v2) or (v == v2 and w == v1):  # Se a aresta conecta os dois vértices especificados
                return aresta_id  # Retorna o ID da aresta encontrada
        return None  # Retorna None se não encontrou a aresta
    
    def _adicionar_historico(self, mensagem):  # Método privado para adicionar mensagens ao histórico
        """Adiciona uma mensagem ao histórico"""
        self.historico.append(mensagem)  # Adiciona a mensagem à lista de histórico
    
    def obter_arestas_arvore_ids(self):  # Método para obter os IDs das arestas da árvore BFS
        """Retorna os IDs das arestas que fazem parte da árvore BFS"""
        return {aresta_id for _, _, aresta_id in self.arvore_bfs}  # Retorna conjunto com IDs das arestas da árvore
    
    def mostrar_relatorio_resumido(self):  # Método para gerar relatório resumido da execução
        """Gera um relatório resumido da execução do BFS"""
        if not self.arvore_bfs:  # Se não há árvore BFS gerada
            return "Nenhuma árvore BFS foi gerada ainda."  # Retorna mensagem indicando que não há dados
        
        relatorio = []  # Lista para armazenar as linhas do relatório
        relatorio.append("=" * 60)  # Linha de separação superior
        relatorio.append("RELATÓRIO - BUSCA EM LARGURA (BFS)")  # Título do relatório
        relatorio.append("=" * 60)  # Linha de separação
        relatorio.append("")  # Linha em branco
        relatorio.append(f"Vértice inicial: {self.vertice_inicial}")  # Vértice inicial usado
        relatorio.append(f"Ordem de visitação: {' → '.join(self.ordem_visitacao)}")  # Ordem de visitação dos vértices
        relatorio.append(f"Vértices alcançados: {len(self.ordem_visitacao)}")  # Quantidade total de vértices visitados
        relatorio.append(f"Arestas na árvore: {len(self.arvore_bfs)}")  # Quantidade de arestas na árvore BFS
        relatorio.append("")  # Linha em branco
        relatorio.append("ÁRVORE BFS (arestas):")  # Seção das arestas da árvore
        for i, (v, w, aresta_id) in enumerate(self.arvore_bfs, 1):  # Para cada aresta da árvore BFS
            peso = None  # Inicializa peso como None
            for aid, (av, aw, ap) in self.operacoes.grafo.arestas.items():  # Busca o peso da aresta
                if aid == aresta_id:  # Se encontrou a aresta correspondente
                    peso = ap  # Armazena o peso
                    break  # Sai do loop
            relatorio.append(f"  {i:2}. {v} ↔ {w} (ID: {aresta_id}, peso: {peso})")  # Adiciona linha da aresta
        
        relatorio.append("")  # Linha em branco
        relatorio.append("ARESTAS EXPLORADAS:")  # Seção das arestas exploradas
        arvore_count = sum(1 for _, _, _, tipo in self.arestas_exploradas if tipo == "arvore")  # Conta arestas da árvore
        nao_arvore_count = sum(1 for _, _, _, tipo in self.arestas_exploradas if tipo == "nao-arvore")  # Conta arestas não da árvore
        relatorio.append(f"  Árvore: {arvore_count} | Não-árvore: {nao_arvore_count}")  # Resumo das contagens
        
        for i, (v, w, aresta_id, tipo) in enumerate(self.arestas_exploradas, 1):  # Para cada aresta explorada
            simbolo = "*" if tipo == "arvore" else "o"  # Define símbolo baseado no tipo da aresta
            relatorio.append(f"  {i:2}. {simbolo} {v} ↔ {w} (ID: {aresta_id}) - {tipo}")  # Adiciona linha da aresta explorada
        
        relatorio.append("")  # Linha em branco
        relatorio.append("=" * 60)  # Linha de separação inferior
        
        return "\n".join(relatorio)  # Junta todas as linhas do relatório e retorna como string
    
    def visualizar_arvore_bfs(self):  # Método para visualizar apenas a árvore BFS
        """Visualiza apenas a árvore BFS em uma nova janela"""
        if not self.arvore_bfs:  # Se não há árvore BFS para visualizar
            return  # Sai do método sem fazer nada
        
        # Cria nova figura para a árvore BFS
        fig, ax = plt.subplots(figsize=(12, 8))  # Cria figura com tamanho específico
        ax.set_title(f"Árvore BFS - Vértice Inicial: {self.vertice_inicial}\n"  # Define título da visualização
                    f"Ordem de visitação: {' → '.join(self.ordem_visitacao)}", 
                    fontsize=14, fontweight='bold', pad=20)  # Configurações de fonte e espaçamento
        
        # Obtém apenas os vértices que fazem parte da árvore BFS
        vertices_arvore = set()  # Conjunto para armazenar vértices da árvore
        for v, w, _ in self.arvore_bfs:  # Para cada aresta da árvore BFS
            vertices_arvore.add(v)  # Adiciona vértice origem
            vertices_arvore.add(w)  # Adiciona vértice destino
        
        # Desenha apenas as arestas da árvore BFS
        for v, w, aresta_id in self.arvore_bfs:  # Para cada aresta da árvore BFS
            x0, y0 = self.operacoes.posicoes[v]  # Obtém posição do vértice origem
            x1, y1 = self.operacoes.posicoes[w]  # Obtém posição do vértice destino
            
            # Aresta da árvore - azul destacado
            ax.plot([x0, x1], [y0, y1], color='blue', linewidth=3, alpha=0.8, zorder=2)  # Desenha linha da aresta
            
            # Mostra peso da aresta
            peso = None  # Inicializa peso como None
            for aid, (av, aw, ap) in self.operacoes.grafo.arestas.items():  # Busca peso da aresta
                if aid == aresta_id:  # Se encontrou a aresta correspondente
                    peso = ap  # Armazena o peso
                    break  # Sai do loop
            
            px, py = (x0 + x1) / 2, (y0 + y1) / 2  # Calcula posição central da aresta para mostrar peso
            ax.text(px, py, str(peso), fontsize=10, fontweight='bold',  # Adiciona texto do peso
                   bbox=dict(boxstyle='round,pad=0.2', facecolor='lightblue', 
                            edgecolor='blue', alpha=0.8),  # Caixa de texto com fundo azul claro
                   ha='center', va='center', zorder=3)  # Centralização e ordem de desenho
        
        # Desenha vértices da árvore
        for i, node in enumerate(self.ordem_visitacao):  # Para cada vértice na ordem de visitação
            x, y = self.operacoes.posicoes[node]  # Obtém posição do vértice
            
            # Cores baseadas na ordem de visitação
            if node == self.vertice_inicial:  # Se é o vértice inicial
                cor = 'red'  # Cor vermelha para destacar
                tamanho = 1200  # Tamanho maior
            else:  # Para outros vértices
                # Gradiente de cor baseado na ordem de visitação
                intensidade = 1.0 - (i / len(self.ordem_visitacao)) * 0.6  # Calcula intensidade da cor
                cor = plt.cm.Blues(intensidade)  # Aplica cor do mapa de cores azul
                tamanho = 1000  # Tamanho padrão
            
            ax.scatter(x, y, s=tamanho, c=cor, edgecolors='black', linewidths=2, zorder=4)  # Desenha o vértice
            ax.text(x, y, node, fontsize=12, fontweight='bold',   # Adiciona rótulo do vértice
                   color='white' if node == self.vertice_inicial else 'black',  # Cor do texto baseada no tipo
                   ha='center', va='center', zorder=5)  # Centralização e ordem de desenho
        
        # Legenda
        legenda = [  # Lista com elementos da legenda
            mpatches.Patch(color='red', label=f'Vértice inicial ({self.vertice_inicial})'),  # Patch vermelho para vértice inicial
            mpatches.Patch(color='lightblue', label='Vértices da árvore'),  # Patch azul claro para vértices da árvore
            mpatches.Patch(color='blue', label='Arestas da árvore BFS')  # Patch azul para arestas da árvore
        ]
        
        ax.legend(handles=legenda, loc='upper left', bbox_to_anchor=(0, 1), fontsize=10)  # Adiciona legenda no canto superior esquerdo
        ax.axis('off')  # Remove eixos para melhor visualização
        ax.set_xlim(-4, 4)  # Define limite horizontal
        ax.set_ylim(-4, 4)  # Define limite vertical
        
        plt.tight_layout()  # Ajusta automaticamente o layout
        plt.show()  # Exibe a visualização
