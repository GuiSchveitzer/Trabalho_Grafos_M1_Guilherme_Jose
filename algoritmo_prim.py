"""
ALGORITMO DE PRIM - ÁRVORE GERADORA MÍNIMA (AGM)

DESCRIÇÃO TEÓRICA:
O Algoritmo de Prim encontra a Árvore Geradora Mínima de um grafo conectado.
A AGM é um subgrafo que:
1. Conecta todos os vértices
2. Não possui ciclos (é uma árvore)
3. Tem o menor peso total possível

FUNCIONAMENTO DO ALGORITMO:
1. Inicia com um vértice arbitrário
2. Mantém uma fila de prioridade com arestas candidatas
3. A cada passo, escolhe a aresta de menor peso que conecta um vértice
   já na AGM com um vértice ainda não incluído
4. Repete até incluir todos os vértices

COMPLEXIDADE:
- Tempo: O(E log V) usando heap binário
- Espaço: O(V + E) para armazenamento

APLICAÇÕES PRÁTICAS:
- Redes de telecomunicações (minimizar custo de cabeamento)
- Redes de transporte (minimizar distância total)
- Circuitos elétricos (minimizar resistência)

Este módulo implementa o algoritmo com visualização passo-a-passo.
"""

import heapq  # Biblioteca para estrutura de dados heap (fila de prioridade)
import matplotlib.pyplot as plt  # Biblioteca para criação de gráficos e visualizações
import matplotlib.patches as mpatches  # Módulo para criação de patches (elementos gráficos) no matplotlib

class AlgoritmoPrim:
    """
    IMPLEMENTAÇÃO DO ALGORITMO DE PRIM
    
    Esta classe encapsula toda a lógica do algoritmo de Prim:
    1. Estruturas de dados otimizadas (heap para fila de prioridade)
    2. Histórico detalhado para visualização passo-a-passo
    3. Cálculo do peso total da AGM
    4. Interface limpa com o sistema de grafos
    
    ATRIBUTOS PRINCIPAIS:
    - operacoes: Interface com a estrutura de grafo
    - agm: Lista de arestas da Árvore Geradora Mínima
    - peso_total_agm: Soma dos pesos de todas as arestas da AGM
    - historico_prim: Lista detalhada de cada passo do algoritmo
    """
    
    def __init__(self, operacoes_grafo):
        """
        INICIALIZAÇÃO DO ALGORITMO DE PRIM
        
        Args:
            operacoes_grafo: Instância de OperacoesGrafo configurada
            
        CONFIGURAÇÃO INICIAL:
        - Armazena referência para o grafo
        - Inicializa estruturas de resultado
        - Prepara histórico para visualização
        """
        self.operacoes = operacoes_grafo  # Armazena referência para as operações do grafo
        self.agm = None                   # Lista de arestas da Árvore Geradora Mínima (resultado final)
        self.peso_total_agm = 0           # Peso total acumulado da AGM (suma de todos os pesos das arestas)
        self.historico_prim = []          # Lista que armazena histórico detalhado de cada passo para visualização
        
    def executar_prim(self, vertice_inicial=None, modo_silencioso=False):
        """
        EXECUÇÃO PRINCIPAL DO ALGORITMO DE PRIM
        
        Implementa o algoritmo clássico de Prim com otimizações:
        1. Fila de prioridade (heap) para eficiência O(log E)
        2. Conjunto para vértices já incluídos (busca O(1))
        3. Histórico detalhado de cada decisão
        4. Cálculo automático de métricas
        
        Args:
            vertice_inicial: Vértice de início (None = escolha automática)
            modo_silencioso: Se True, não exibe logs de execução
            
        Returns:
            tuple: (arestas_agm, peso_total, historico_passos)
        """
        if not self.operacoes.grafo.vertices:  # Verifica se o grafo possui vértices
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível mensagem de erro
            return [], 0, []  # Retorna listas vazias e peso zero indicando que não há resultado
            
        if vertice_inicial is None or vertice_inicial not in self.operacoes.grafo.vertices:  # Se vértice inicial não foi especificado ou não existe
            vertice_inicial = list(self.operacoes.grafo.vertices)[0]  # Escolhe o primeiro vértice disponível
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível mensagem informativa
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão de início do algoritmo
        
        # Inicialização
        vertices_na_agm = {vertice_inicial}  # Conjunto de vértices já incluídos na AGM (inicia com vértice inicial)
        arestas_agm = []  # Lista que armazenará as arestas da Árvore Geradora Mínima
        peso_total = 0  # Acumulador do peso total da AGM
        historico = []  # Lista para armazenar o histórico de cada passo
        
        # Heap de prioridade: (peso, vertice_origem, vertice_destino, id_aresta)
        heap_arestas = []  # Lista que funcionará como heap para priorizar arestas por peso
        
        # Adiciona todas as arestas do vértice inicial ao heap
        for id_aresta, (v, w, peso) in self.operacoes.grafo.arestas.items():  # Para cada aresta no grafo
            if v == vertice_inicial:  # Se a aresta tem origem no vértice inicial
                heapq.heappush(heap_arestas, (peso, v, w, id_aresta))  # Adiciona ao heap com prioridade pelo peso
            elif w == vertice_inicial:  # Se a aresta tem destino no vértice inicial (grafo não dirigido)
                heapq.heappush(heap_arestas, (peso, w, v, id_aresta))  # Adiciona ao heap invertendo origem e destino
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão do estado inicial
        
        passo = 1  # Contador para numerar os passos do algoritmo
        
        # Loop principal do algoritmo de Prim
        while heap_arestas and len(vertices_na_agm) < len(self.operacoes.grafo.vertices):  # Continua enquanto há arestas e vértices para adicionar
            # Pega a aresta de menor peso
            peso_atual, v_origem, v_destino, id_aresta = heapq.heappop(heap_arestas)  # Remove e retorna aresta com menor peso
            
            # Verifica se a aresta cria um ciclo (ambos vértices já estão na AGM)
            if v_destino in vertices_na_agm:  # Se o vértice destino já está na AGM
                continue  # Pula esta aresta para evitar criar ciclo
            
            # Adiciona a aresta à AGM
            arestas_agm.append((v_origem, v_destino, peso_atual, id_aresta))  # Adiciona aresta à lista da AGM
            vertices_na_agm.add(v_destino)  # Adiciona vértice destino ao conjunto de vértices na AGM
            peso_total += peso_atual  # Acumula peso da aresta ao peso total
            
            # Registra o passo para o histórico
            historico.append({  # Adiciona entrada no histórico com informações do passo atual
                'passo': passo,  # Número do passo atual
                'aresta_adicionada': (v_origem, v_destino, peso_atual, id_aresta),  # Aresta que foi adicionada à AGM
                'vertices_na_agm': vertices_na_agm.copy(),  # Cópia do conjunto de vértices na AGM até este passo
                'arestas_na_agm': arestas_agm.copy(),  # Cópia da lista de arestas na AGM até este passo
                'peso_acumulado': peso_total  # Peso total acumulado até este passo
            })
            
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível impressão do passo atual
            
            # Adiciona todas as arestas do novo vértice ao heap
            for id_nova_aresta, (v, w, peso) in self.operacoes.grafo.arestas.items():  # Para cada aresta no grafo
                if v == v_destino and w not in vertices_na_agm:  # Se aresta tem origem no novo vértice e destino fora da AGM
                    heapq.heappush(heap_arestas, (peso, v, w, id_nova_aresta))  # Adiciona ao heap de prioridade
                elif w == v_destino and v not in vertices_na_agm:  # Se aresta tem destino no novo vértice e origem fora da AGM
                    heapq.heappush(heap_arestas, (peso, w, v, id_nova_aresta))  # Adiciona ao heap invertendo origem/destino
            
            passo += 1  # Incrementa contador de passos
            if not modo_silencioso:  # Se não está em modo silencioso
                pass  # Placeholder para possível impressão de fim de passo
        
        # Salva os resultados
        self.agm = arestas_agm  # Armazena lista final de arestas da AGM
        self.peso_total_agm = peso_total  # Armazena peso total final da AGM
        self.historico_prim = historico  # Armazena histórico completo de todos os passos
        
        if not modo_silencioso:  # Se não está em modo silencioso
            pass  # Placeholder para possível impressão de conclusão
        
        return arestas_agm, peso_total, historico  # Retorna resultados: arestas da AGM, peso total e histórico
    
    def obter_arestas_agm_ids(self):  # Método para obter IDs das arestas da AGM
        """Retorna apenas os IDs das arestas que fazem parte da AGM"""
        if not self.agm:  # Se não há AGM calculada
            return set()  # Retorna conjunto vazio
        return {id_aresta for _, _, _, id_aresta in self.agm}  # Retorna conjunto com IDs das arestas da AGM
    
    def mostrar_relatorio_resumido(self):  # Método para gerar relatório resumido
        """Mostra relatório resumido do algoritmo de Prim"""
        if not self.agm:  # Se não há AGM calculada
            return "Execute primeiro o algoritmo de Prim!"  # Retorna mensagem de erro
        
        # Informações básicas
        peso_total_original = sum(peso for _, _, peso in self.operacoes.grafo.get_arestas())  # Calcula peso total do grafo original
        economia = peso_total_original - self.peso_total_agm  # Calcula economia obtida pela AGM
        economia_pct = (economia / peso_total_original * 100) if peso_total_original > 0 else 0  # Calcula percentual de economia
        
        relatorio = []  # Lista para armazenar as linhas do relatório
        relatorio.append("ÁRVORE GERADORA MÍNIMA (ALGORITMO DE PRIM)")  # Título do relatório
        relatorio.append("=" * 50)  # Linha de separação
        relatorio.append(f"Grafo Original: {len(self.operacoes.grafo.vertices)} vértices, {len(self.operacoes.grafo.arestas)} arestas")  # Informações do grafo original
        relatorio.append(f"AGM: {len(self.agm)} arestas, Peso Total: {self.peso_total_agm}")  # Informações da AGM
        relatorio.append(f"Economia: {economia} ({economia_pct:.1f}%)")  # Economia obtida
        relatorio.append("")  # Linha em branco
        relatorio.append("Arestas da AGM:")  # Seção das arestas
        for i, (v, w, peso, id_aresta) in enumerate(self.agm, 1):  # Para cada aresta da AGM
            relatorio.append(f"   {i}. {id_aresta}: {v} - {w} (peso: {peso})")  # Detalhes da aresta
        
        return "\n".join(relatorio)  # Junta todas as linhas e retorna como string
    
    def visualizar_agm(self):  # Método para visualizar a Árvore Geradora Mínima
        """Mostra apenas a Árvore Geradora Mínima em uma nova janela"""
        if not self.agm:  # Se não há AGM calculada
            return  # Sai do método sem fazer nada
        
        # Cria nova figura para mostrar apenas a AGM
        fig, ax = plt.subplots(figsize=(12, 8))  # Cria figura com tamanho específico
        fig.suptitle('Árvore Geradora Mínima (Algoritmo de Prim)', fontsize=16, fontweight='bold')  # Define título principal
        
        # Desenha apenas as arestas da AGM
        for v, w, peso, id_aresta in self.agm:  # Para cada aresta da AGM
            x0, y0 = self.operacoes.posicoes[v]  # Obtém posição do vértice origem
            x1, y1 = self.operacoes.posicoes[w]  # Obtém posição do vértice destino
            
            # Aresta da AGM com destaque verde
            ax.plot([x0, x1], [y0, y1], color='darkgreen', linewidth=4, alpha=0.8, zorder=2)  # Desenha linha da aresta
            
            # Peso da aresta
            px, py = (x0 + x1) / 2, (y0 + y1) / 2  # Calcula posição central para mostrar peso
            ax.text(px, py, str(peso), fontsize=12, fontweight='bold',  # Adiciona texto do peso
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightgreen', 
                             edgecolor='darkgreen', alpha=0.9),  # Caixa de texto verde
                    ha='center', va='center', zorder=3)  # Centralização e ordem de desenho
        
        # Desenha todos os vértices (mesmo os não conectados diretamente)
        for node in self.operacoes.grafo.vertices:  # Para cada vértice do grafo
            x, y = self.operacoes.posicoes[node]  # Obtém posição do vértice
            ax.scatter(x, y, s=1500, c='lightgreen', edgecolors='darkgreen',   # Desenha vértice em verde claro
                      linewidths=3, zorder=4)  # Com borda verde escura
            ax.text(x, y, node, fontsize=14, fontweight='bold',   # Adiciona rótulo do vértice
                   color='darkgreen', ha='center', va='center', zorder=5)  # Em verde escuro e centralizado
        
        # Configurações do gráfico
        ax.set_title(f'AGM: {len(self.agm)} arestas conectando {len(self.operacoes.grafo.vertices)} vértices\n'  # Define título com informações
                    f'Peso Total: {self.peso_total_agm}',   # Inclui peso total
                    fontsize=14, fontweight='bold', pad=20)  # Configurações de fonte
        
        # Legenda
        legenda = [  # Lista com elementos da legenda
            mpatches.Patch(color='darkgreen', label=f'Arestas da AGM ({len(self.agm)})'),  # Patch verde escuro para arestas
            mpatches.Patch(color='lightgreen', label=f'Vértices ({len(self.operacoes.grafo.vertices)})')  # Patch verde claro para vértices
        ]
        ax.legend(handles=legenda, loc='upper right', fontsize=12)  # Adiciona legenda no canto superior direito
        
        ax.axis('off')  # Remove eixos para melhor visualização
        ax.set_xlim(-5, 5)  # Define limite horizontal
        ax.set_ylim(-4, 4)  # Define limite vertical
        
        # Adiciona informações extras
        info_texto = f"Algoritmo de Prim - Peso total: {self.peso_total_agm}"  # Texto informativo
        ax.text(0, -3.5, info_texto, ha='center', va='center',   # Adiciona texto na parte inferior
               fontsize=12, fontweight='bold',  # Configurações de fonte
               bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow',   # Caixa amarelo claro
                        edgecolor='orange', alpha=0.8))  # Com borda laranja
        
        plt.tight_layout()  # Ajusta automaticamente o layout
        plt.show()  # Exibe a visualização
        return fig  # Retorna a figura criada
