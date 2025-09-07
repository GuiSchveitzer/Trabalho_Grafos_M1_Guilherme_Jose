"""
Sistema Unificado de Visualização de Algoritmos em Grafos

DESCRIÇÃO GERAL:
    Este sistema implementa uma solução completa e interativa para visualização
    e execução de algoritmos fundamentais em Teoria dos Grafos. O diferencial
    está na capacidade de alternar dinamicamente entre grafos dirigidos e 
    não dirigidos, preservando o estado e adaptando a interface automaticamente.

ALGORITMOS IMPLEMENTADOS:
    • PRIM: Árvore Geradora Mínima (grafos não dirigidos)
    • BFS: Busca em Largura (ambos os tipos)  
    • DFS: Busca em Profundidade (ambos os tipos)
    • ROY: Componentes Fortemente Conexas (grafos dirigidos)

INOVAÇÕES TÉCNICAS:
    1. Interface adaptativa que muda conforme o tipo de grafo
    2. Sistema de preservação de estado entre alternâncias
    3. Navegação passo-a-passo unificada para todos os algoritmos
    4. Visualização inteligente com setas direcionais e cores significativas
    5. Drag & Drop para reorganização visual interativa

ARQUITETURA:
    - SistemaUnificadoGrafos: Classe principal coordenadora
    - Interface baseada em matplotlib com botões interativos
    - Estrutura de dados: lista de adjacência para eficiência
    - Sistema de eventos para interação do usuário

COMPLEXIDADE:
    - 1641 linhas de código otimizado
    - Funções auxiliares para reutilização de código
    - Comentários detalhados para facilitar manutenção
"""

import tkinter as tk
from tkinter import messagebox, simpledialog
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.widgets import Button
import numpy as np
import random

# Importa os módulos de algoritmos especializados
from operacoes_grafo import OperacoesGrafo
from algoritmo_prim import AlgoritmoPrim
from algoritmo_bfs import AlgoritmoBFS
from algoritmo_dfs import AlgoritmoDFS
from algoritmo_roy import AlgoritmoRoy

class SistemaUnificadoGrafos:
    """
    CLASSE PRINCIPAL DO SISTEMA UNIFICADO
    
    Esta classe coordena todos os aspectos do sistema:
    - Gerenciamento de interface adaptativa
    - Controle de algoritmos e navegação passo-a-passo  
    - Preservação de estado entre tipos de grafo
    - Interação visual com drag & drop
    
    PONTOS DE DESTAQUE PARA APRESENTAÇÃO:
    1. Interface que se adapta automaticamente ao tipo de grafo
    2. Sistema de navegação unificado para diferentes algoritmos
    3. Preservação inteligente de estado sem perda de dados
    4. Visualização rica com feedback visual imediato
    """
    
    # CONSTANTES DE VISUALIZAÇÃO
    # Essas constantes padronizam a aparência e facilitam manutenção
    FONTE_VERTICE = 12          # Tamanho da fonte nos vértices
    FONTE_TITULO = 14           # Tamanho da fonte no título
    TAMANHO_NORMAL = 1000       # Tamanho padrão dos vértices
    TAMANHO_DESTACADO = 1200    # Tamanho de vértices em destaque
    LARGURA_BORDA_NORMAL = 2    # Largura da borda padrão
    LARGURA_BORDA_DESTACADA = 3 # Largura da borda em destaque
    
    def __init__(self):
        """
        INICIALIZAÇÃO DO SISTEMA
        
        Configura todas as estruturas necessárias:
        - Estados para preservação de dados
        - Variáveis de controle dos algoritmos
        - Interface gráfica inicial
        """
        
        # GRAFO PRINCIPAL: Inicia como não dirigido (mais intuitivo para usuários)
        self.operacoes = OperacoesGrafo(dirigido=False)
        
        # CONTROLE DE ALGORITMOS TRADICIONAIS (PRIM, BFS, DFS)
        # Essas variáveis controlam a navegação passo-a-passo
        self.algoritmo_ativo = None     # Instância do algoritmo atual
        self.tipo_algoritmo = None      # Tipo: 'prim', 'bfs', 'dfs'
        self.passo_atual = -1           # Índice do passo atual (-1 = não iniciado)
        self.historico_passos = []      # Lista com todos os passos do algoritmo
        self.total_passos = 0           # Quantidade total de passos
        
        # CONTROLE DE DRAG & DROP
        # Permite ao usuário reorganizar vértices arrastando-os
        self.node_sendo_arrastado = None # Vértice sendo arrastado atualmente
        self.offset_x = 0               # Deslocamento horizontal para arrastar vértices com precisão
        self.offset_y = 0               # Deslocamento vertical para arrastar vértices com precisão  
        self.press = None               # Dados do evento de clique do mouse (coordenadas e estado)
        
        # CONTROLE ESPECÍFICO DO ALGORITMO DE ROY (apenas grafos dirigidos)
        # O algoritmo de Roy requer controle especial por ser mais complexo
        self.algoritmo_roy_ativo = None     # Instância ativa do algoritmo de Roy (None quando não está executando)
        self.passo_a_passo_ativo = False    # Flag que indica se Roy está em modo passo-a-passo interativo
        self.mensagem_passo = ""            # Mensagem descritiva do passo atual para mostrar ao usuário
        self.algoritmo_atual = None         # String identificando algoritmo em execução: 'roy', 'prim', 'bfs', 'dfs'
        self.vertice_inicial_roy = None     # Vértice inicial escolhido pelo usuário para algoritmo de Roy
        
        # SISTEMA DE PRESERVAÇÃO DE ESTADO
        # INOVAÇÃO PRINCIPAL: Permite alternar entre dirigido/não dirigido sem perder dados
        self.estado_nao_dirigido = None     # Salva estado do grafo não dirigido
        self.estado_dirigido = None         # Salva estado do grafo dirigido
        
        # INTERFACE GRÁFICA
        # Configuração inicial da visualização
        self.fig = None                     # Figura matplotlib principal
        self.ax = None                      # Eixos principais do gráfico
        self.botoes = {}                    # Dicionário com todos os botões
        self.ax_botoes = {}                 # Eixos dos botões
        self.offset_y = 0               # Offset Y para drag preciso
        self.press = None               # Estado do clique do mouse
        
        # CONTROLE ESPECÍFICO DO ALGORITMO ROY (grafos dirigidos)
        # Roy é mais complexo e precisa de controles especiais
        self.algoritmo_roy_ativo = None  # Instância do algoritmo Roy
        self.passo_a_passo_ativo = False # Se Roy está em modo passo-a-passo
        self.mensagem_passo = ""        # Mensagem explicativa do passo atual
        self.algoritmo_atual = None     # 'roy', 'prim', 'bfs', 'dfs' ou None
        self.vertice_inicial_roy = None # Vértice inicial escolhido para Roy
        
        # SISTEMA DE PRESERVAÇÃO DE ESTADO
        # INOVAÇÃO TÉCNICA: Mantém estados separados para cada tipo de grafo
        # Permite alternar entre dirigido/não dirigido sem perder dados
        self.estado_nao_dirigido = {
            'vertices': set(),           # Conjunto de vértices
            'arestas': {},              # Dicionário de arestas  
            'adjacencia': {},           # Lista de adjacência
            'posicoes': {},             # Posições visuais dos vértices
            'contador_arestas': 1       # Contador para IDs únicos
        }
        self.estado_dirigido = {
            'vertices': set(),
            'arestas': {},
            'adjacencia': {},
            'posicoes': {},
            'contador_arestas': 1
        }
        
        # CONFIGURAÇÃO DA INTERFACE TKINTER
        # Necessária para dialogs de entrada de dados
        self.root = tk.Tk()
        self.root.withdraw()  # Esconde janela principal (usamos só matplotlib)
        
        # INICIALIZAÇÃO DO SISTEMA
        # Cria grafo exemplo inicial, mas NÃO configura interface ainda
        # A interface será configurada apenas quando mostrar() for chamado
        self.criar_grafo_exemplo()    # Cria grafo inicial baseado no tipo
        self.salvar_estado_atual()    # Salva estado inicial
        # NOTA: setup_interface() será chamado apenas em mostrar() para evitar duplicação

    def criar_grafo_exemplo(self):
        """
        CRIAÇÃO DE GRAFOS EXEMPLO PARA DEMONSTRAÇÃO
        
        Este método é FUNDAMENTAL para a apresentação pois:
        1. Cria exemplos adequados para cada tipo de grafo
        2. Demonstra diferentes estruturas de grafos
        3. Facilita testes dos algoritmos
        4. Mostra a diferença entre grafos dirigidos e não dirigidos
        
        ESTRATÉGIA: Grafos diferentes para cada tipo para maximizar a demonstração
        """
        
        if self.operacoes.grafo.dirigido:
            # GRAFO DIRIGIDO: Exemplo simples mas efetivo para demonstrar ROY
            # Ideal para mostrar componentes fortemente conexas
            vertices = ['0', '1', '2', '3', '4', '5']
            for v in vertices:
                self.operacoes.inserir_vertice(v)
            
            # POSICIONAMENTO ESTRATÉGICO: Layout que facilita visualização das setas
            self.operacoes.posicoes = {
                '0': (-4, 0),   # Esquerda - vértice isolado
                '2': (-1, 2),   # Superior centro
                '1': (2, 2),    # Superior direita  
                '4': (0, 0),    # Centro - ponto de convergência
                '3': (-1, -2),  # Inferior esquerda
                '5': (2, -2)    # Inferior direita
            }
            
            # ARESTAS DIRIGIDAS: Criadas para formar componentes conexas interessantes
            arestas = [
                # Do vértice 0
                ('0', '2', 1),
                ('0', '4', 1),
                ('0', '3', 1),
                # Do vértice 1
                ('1', '2', 1),
                ('1', '4', 1),
                # Do vértice 2
                ('2', '4', 1),
                # Do vértice 3
                ('3', '4', 1),
                ('3', '5', 1),
                # Do vértice 4
                ('4', '5', 1),
                # Do vértice 5
                ('5', '1', 1)
            ]
            
        else:
            # GRAFO NÃO DIRIGIDO: Exemplo complexo com 11 vértices
            # OBJETIVO: Demonstrar efetivamente os algoritmos PRIM, BFS, DFS
            # Este grafo tem pesos variados para mostrar como PRIM encontra a AGM
            vertices = ["Central", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
            for v in vertices:
                self.operacoes.inserir_vertice(v)

            # POSICIONAMENTO ESTRATÉGICO: Layout que facilita visualização dos algoritmos
            # Vértice central conecta a vários outros, criando múltiplos caminhos
            self.operacoes.posicoes = {
                "Central": (0, 0),     # Centro - hub principal
                "A": (-3, 3),          # Superior esquerdo
                "B": (-1, 3),          # Superior esquerdo-centro
                "C": (1, 1),           # Centro-direito
                "D": (3, 1),           # Direita
                "E": (3, -1),          # Direita-baixo
                "F": (1, -3),          # Inferior direito
                "G": (-1, -1),         # Centro-esquerdo
                "H": (-3, -1),         # Esquerda
                "I": (-1, 1),          # Centro-esquerdo-cima
                "J": (-3, 1)           # Esquerda-centro
            }

            # ARESTAS COM PESOS VARIADOS: Essenciais para demonstrar PRIM
            # Pesos diferentes permitem mostrar como o algoritmo escolhe as menores arestas
            arestas = [
                # Conexões do vértice central (hub)
                ("Central", "I", 5), ("Central", "G", 2), ("Central", "C", 11), ("Central", "F", 5),
                # Conexões laterais - criam caminhos alternativos
                ("A", "B", 3), ("A", "J", 9), ("B", "I", 9), ("B", "C", 16),
                ("C", "I", 19), ("C", "F", 20), ("C", "E", 3), ("C", "D", 11),
                ("D", "E", 3), ("E", "F", 14), ("F", "G", 12), ("G", "H", 10),
                ("G", "I", 6), ("H", "I", 8), ("H", "J", 3), ("I", "J", 6)
            ]
        
        # INSERÇÃO DAS ARESTAS: Etapa final da criação do grafo exemplo
        # Para ambos os tipos de grafo, inserimos todas as arestas definidas
        for origem, destino, peso in arestas:
            self.operacoes.inserir_aresta(origem, destino, peso)

    def setup_interface(self):
        """
        CONFIGURAÇÃO DA INTERFACE GRÁFICA PRINCIPAL
        
        Este método configura toda a base visual do sistema:
        1. Cria a figura matplotlib principal
        2. Configura eventos de mouse para drag & drop
        3. Define o layout base da interface
        
        IMPORTANTE: Esta é a base que permitirá toda interação visual
        """
        # =============================================================================
        # FIGURA PRINCIPAL: Tamanho otimizado para apresentações
        # =============================================================================
        self.fig, self.ax = plt.subplots(figsize=(16, 10))                 # Janela grande para melhor visualização
        plt.subplots_adjust(bottom=0.20, left=0.05, right=0.95, top=0.9)  # Margens otimizadas para botões
        
        # =============================================================================
        # CONECTA EVENTOS DE DRAG AND DROP - Idêntico aos arquivos funcionais
        # =============================================================================
        self.fig.canvas.mpl_connect('button_press_event', self.on_press)   # Início do drag (pressionar mouse)
        self.fig.canvas.mpl_connect('motion_notify_event', self.on_motion) # Durante o drag (mover mouse)
        self.fig.canvas.mpl_connect('button_release_event', self.on_release) # Fim do drag (soltar mouse)
        
        # =============================================================================
        # FINALIZAÇÃO DA CONFIGURAÇÃO
        # =============================================================================
        self.criar_controles()        # Cria todos os botões e controles interativos
        self.atualizar_visualizacao() # Desenha o estado inicial na tela
        
    def mostrar(self):
        """
        MÉTODO PRINCIPAL DE INICIALIZAÇÃO E EXIBIÇÃO
        
        Este é o ponto de entrada principal do sistema:
        1. Configura toda a interface gráfica
        2. Cria o grafo exemplo inicial
        3. Configura todos os controles e botões
        4. Exibe a interface ao usuário
        5. Gerencia recursos adequadamente
        
        FLUXO DE EXECUÇÃO:
        1. Setup da interface base
        2. Criação do grafo exemplo
        3. Criação dos controles
        4. Visualização inicial
        5. Exibição da interface
        """
        # =============================================================================
        # PASSO 1: CONFIGURAÇÃO DA BASE GRÁFICA
        # =============================================================================
        self.setup_interface()          # Configura matplotlib, eventos e layout base
        
        # =============================================================================
        # PASSO 2: CRIAÇÃO DO CONTEÚDO INICIAL  
        # =============================================================================
        self.criar_grafo_exemplo()      # Cria grafo adequado ao tipo atual (dirigido/não-dirigido)
        
        # =============================================================================
        # PASSO 3: CONFIGURAÇÃO DOS CONTROLES  
        # =============================================================================
        self.criar_controles()          # Botões adaptativos e controles de manipulação
        
        # =============================================================================
        # PASSO 4: VISUALIZAÇÃO INICIAL
        # =============================================================================
        self.atualizar_visualizacao()   # Mostra o grafo criado na tela
        
        # =============================================================================
        # PASSO 5: EXIBIÇÃO DA INTERFACE
        # =============================================================================
        plt.show()                      # Abre a janela matplotlib para interação do usuário
        
        # =============================================================================
        # PASSO 6: LIMPEZA DE RECURSOS
        # =============================================================================
        # Garante que recursos Tkinter sejam liberados adequadamente após o uso
        if hasattr(self, 'root'):       # Verifica se o objeto Tkinter foi criado
            try:
                self.root.destroy()     # Destrói a janela Tkinter (usada apenas para dialogs)
            except:
                pass                    # Ignora erros de limpeza (janela pode já estar fechada)

    def criar_controles(self):
        """
        CRIAÇÃO DE TODOS OS CONTROLES DA INTERFACE
        
        Organiza a criação de:
        1. Botões de algoritmos (adaptativos ao tipo de grafo)
        2. Botão de alternância de tipo
        3. Controles de manipulação do grafo
        4. Controles de navegação dos algoritmos
        
        LAYOUT ESTRATÉGICO: Botões organizados por frequência de uso
        """
        
        # =============================================================================
        # BOTÕES DE ALGORITMOS: Adaptativos baseados no tipo de grafo
        # =============================================================================
        self.criar_botoes_algoritmos()  # Cria botões específicos para o tipo atual (dirigido/não-dirigido)
        
        # =============================================================================
        # BOTÃO DE ALTERNÂNCIA: Permite mudança dinâmica de tipo
        # =============================================================================
        # Posicionado no canto superior direito para fácil acesso
        ax_tipo = plt.axes([0.75, 0.06, 0.12, 0.05])                       # Define área do botão
        tipo_texto = "→ Dirigido" if not self.operacoes.grafo.dirigido else "→ Não Dirigido"  # Texto dinâmico
        self.btn_tipo = Button(ax_tipo, tipo_texto)                         # Cria botão com texto apropriado
        self.btn_tipo.on_clicked(self.alternar_tipo_grafo)                  # Conecta ação de alternância
        
        # =============================================================================
        # LINHA 1: CONTROLES DE MANIPULAÇÃO (mais usados pelo usuário)
        # =============================================================================
        # Layout horizontal com botões de manipulação básica do grafo
        ax_add_vertice = plt.axes([0.02, 0.12, 0.09, 0.05])               # Botão para adicionar vértice
        ax_add_aresta = plt.axes([0.12, 0.12, 0.09, 0.05])                # Botão para adicionar aresta  
        ax_rem_vertice = plt.axes([0.22, 0.12, 0.09, 0.05])               # Botão para remover vértice
        ax_rem_aresta = plt.axes([0.32, 0.12, 0.09, 0.05])                # Botão para remover aresta
        ax_limpar = plt.axes([0.42, 0.12, 0.07, 0.05])                    # Botão para limpar grafo
        ax_info = plt.axes([0.50, 0.12, 0.07, 0.05])                      # Botão para mostrar informações
        
        # Criação dos objetos Button do matplotlib
        self.btn_add_vertice = Button(ax_add_vertice, 'Add Vértice')       # Botão verde para adicionar vértices
        self.btn_add_aresta = Button(ax_add_aresta, 'Add Aresta')          # Botão azul para adicionar arestas
        self.btn_rem_vertice = Button(ax_rem_vertice, 'Rem Vértice')       # Botão vermelho para remover vértices
        self.btn_rem_aresta = Button(ax_rem_aresta, 'Rem Aresta')          # Botão laranja para remover arestas
        self.btn_limpar = Button(ax_limpar, 'Limpar')                      # Botão para resetar grafo
        self.btn_info = Button(ax_info, 'Info')                            # Botão para exibir estatísticas
        
        # Conecta cada botão à sua respectiva função de callback
        self.btn_add_vertice.on_clicked(self.adicionar_vertice)            # Conecta ao método de adição de vértice
        self.btn_add_aresta.on_clicked(self.adicionar_aresta)              # Conecta ao método de adição de aresta
        self.btn_rem_vertice.on_clicked(self.remover_vertice)              # Conecta ao método de remoção de vértice
        self.btn_rem_aresta.on_clicked(self.remover_aresta)                # Conecta ao método de remoção de aresta
        self.btn_limpar.on_clicked(self.limpar_grafo)                      # Conecta ao método de limpeza completa
        self.btn_info.on_clicked(self.mostrar_info)                        # Conecta ao método de exibição de informações
        
        # =============================================================================
        # LINHA 2: CONTROLES DE NAVEGAÇÃO PASSO-A-PASSO (para algoritmos ativos)
        # =============================================================================
        # Estes controles permitem navegação detalhada durante execução de algoritmos
        ax_resetar = plt.axes([0.02, 0.06, 0.08, 0.05])                   # Área do botão de reset
        ax_anterior = plt.axes([0.11, 0.06, 0.08, 0.05])                  # Área do botão anterior
        ax_proximo = plt.axes([0.20, 0.06, 0.08, 0.05])                   # Área do botão próximo
        ax_final = plt.axes([0.29, 0.06, 0.08, 0.05])                     # Área do botão final
        
        # Criação dos botões com labels intuitivos
        self.btn_resetar = Button(ax_resetar, 'Resetar')                   # Reinicia o algoritmo atual
        self.btn_anterior = Button(ax_anterior, '← Anterior')              # Retrocede um passo no algoritmo
        self.btn_proximo = Button(ax_proximo, 'Próximo →')                 # Avança um passo no algoritmo
        self.btn_final = Button(ax_final, 'Final')                         # Salta para o resultado final
        
        # Conecta os eventos de clique aos métodos correspondentes
        self.btn_resetar.on_clicked(self.resetar_algoritmo)                # Conecta reset de algoritmo
        self.btn_anterior.on_clicked(self.passo_anterior)                  # Conecta navegação anterior
        self.btn_proximo.on_clicked(self.proximo_passo)                    # Conecta navegação próxima
        self.btn_final.on_clicked(self.ir_para_final)                      # Conecta salto para final

    def criar_botoes_algoritmos(self):
        """
        CRIAÇÃO DINÂMICA DE BOTÕES BASEADA NO TIPO DE GRAFO
        
        Esta é uma das INOVAÇÕES PRINCIPAIS do sistema:
        1. Interface adaptativa que muda automaticamente
        2. Botões específicos para cada tipo de grafo
        3. Limpeza automática de botões antigos
        4. Posicionamento preciso para melhor usabilidade
        
        ESTRATÉGIA: 
        - Grafo NÃO dirigido: PRIM, BFS, DFS
        - Grafo DIRIGIDO: ROY, BFS, DFS
        """
        
        # LIMPEZA DE BOTÕES ANTIGOS: Essencial para alternância de tipos
        botoes_para_remover = ['btn_prim', 'btn_bfs', 'btn_dfs', 'btn_roy_passo']
        
        # Remove todos os botões de algoritmos existentes para evitar sobreposição
        for nome_botao in botoes_para_remover:
            if hasattr(self, nome_botao):
                try:
                    # Remove o botão do matplotlib de forma segura
                    botao = getattr(self, nome_botao)
                    if hasattr(botao, 'ax') and botao.ax:
                        botao.ax.remove()
                    delattr(self, nome_botao)
                except:
                    pass  # Ignora erros na remoção
        
        # REDESENHO: Força atualização visual para limpar botões antigos
        self.fig.canvas.draw()
        
        if self.operacoes.grafo.dirigido:
            # INTERFACE PARA GRAFO DIRIGIDO
            # Posicionamento estratégico: superior direito para não cobrir o grafo
            ax_bfs = plt.axes([0.75, 0.12, 0.08, 0.05])        # BFS
            ax_dfs = plt.axes([0.84, 0.12, 0.08, 0.05])        # DFS  
            ax_roy_passo = plt.axes([0.93, 0.12, 0.06, 0.05])  # ROY (algoritmo específico)
            
            # CRIAÇÃO DOS BOTÕES com labels claros
            self.btn_bfs = Button(ax_bfs, 'BFS')
            self.btn_dfs = Button(ax_dfs, 'DFS')
            self.btn_roy_passo = Button(ax_roy_passo, 'Roy')
            
            self.btn_bfs.on_clicked(lambda event: self.carregar_algoritmo('bfs'))
            self.btn_dfs.on_clicked(lambda event: self.carregar_algoritmo('dfs'))
            self.btn_roy_passo.on_clicked(self.iniciar_roy_passo_a_passo)
                
        else:
            # Grafo não dirigido: PRIM, BFS, DFS (área superior direita)
            ax_prim = plt.axes([0.75, 0.12, 0.08, 0.05])
            ax_bfs = plt.axes([0.84, 0.12, 0.08, 0.05])
            ax_dfs = plt.axes([0.93, 0.12, 0.06, 0.05])
            
            self.btn_prim = Button(ax_prim, 'PRIM')
            self.btn_bfs = Button(ax_bfs, 'BFS')
            self.btn_dfs = Button(ax_dfs, 'DFS')
            
            self.btn_prim.on_clicked(lambda event: self.carregar_algoritmo('prim'))
            self.btn_bfs.on_clicked(lambda event: self.carregar_algoritmo('bfs'))
            self.btn_dfs.on_clicked(lambda event: self.carregar_algoritmo('dfs'))

    def alternar_tipo_grafo(self, event):
        """
        ALTERNÂNCIA DINÂMICA ENTRE TIPOS DE GRAFO
        
        Esta é a PRINCIPAL INOVAÇÃO do sistema:
        1. Permite mudança completa de tipo sem perda de dados
        2. Sistema inteligente de preservação de estado
        3. Interface se adapta automaticamente
        4. Cada tipo mantém seu grafo independentemente
        
        FLUXO DO PROCESSO:
        1. Salva estado atual antes da mudança
        2. Cria novo sistema de operações
        3. Carrega estado salvo ou cria exemplo
        4. Atualiza interface completamente
        
        BENEFÍCIO: Usuário pode alternar livremente entre tipos de grafo
        """
        dirigido_novo = not self.operacoes.grafo.dirigido  # Inverte o tipo atual
        
        # PASSO 1: PRESERVAÇÃO DO ESTADO ATUAL
        # Salva tudo que o usuário fez no tipo atual antes de mudar
        self.salvar_estado_atual()
        
        # PASSO 2: CRIAÇÃO DO NOVO SISTEMA
        # Cria completamente novo sistema de operações com o novo tipo
        self.operacoes = OperacoesGrafo(dirigido=dirigido_novo)
        
        # PASSO 3: RECUPERAÇÃO INTELIGENTE DE DADOS
        # Verifica se já existe um grafo salvo para o novo tipo
        estado_novo = self.estado_dirigido if dirigido_novo else self.estado_nao_dirigido
        
        if estado_novo and estado_novo.get('vertices'):  # Existe estado salvo? Carrega!
            self.carregar_estado_salvo()
        else:  # Não existe? Cria exemplo padrão para o novo tipo
            self.criar_grafo_exemplo()
            self.salvar_estado_atual()  # Salva o exemplo para futuras alternâncias
        
        # PASSO 4: LIMPEZA E RESET
        # Reseta qualquer algoritmo que estava sendo executado
        self.resetar_tudo()
        
        # PASSO 5: ATUALIZAÇÃO DA INTERFACE
        # Atualiza o texto do botão para refletir a próxima ação possível
        tipo_texto = "→ Dirigido" if not dirigido_novo else "→ Não Dirigido"
        self.btn_tipo.label.set_text(tipo_texto)
        
        # Recria todos os botões de algoritmos para o novo tipo
        self.criar_botoes_algoritmos()
        
        # Atualiza a visualização com o novo grafo
        self.atualizar_visualizacao()

    def resetar_tudo(self):
        """
        RESET COMPLETO DE TODOS OS ALGORITMOS E ESTADOS
        
        Este método é crucial para limpeza entre execuções:
        1. Limpa algoritmos tradicionais (PRIM, BFS, DFS)  
        2. Limpa algoritmo específico ROY
        3. Reset de estados de navegação
        4. Preparação para nova execução
        
        USADO QUANDO: Trocar tipo de grafo, iniciar novo algoritmo, reset manual
        """
        # =============================================================================
        # RESET DE ALGORITMOS TRADICIONAIS (PRIM, BFS, DFS)
        # =============================================================================
        self.algoritmo_ativo = None         # Remove instância ativa do algoritmo
        self.tipo_algoritmo = None          # Remove tipo de algoritmo atual
        self.passo_atual = -1              # Volta para estado inicial (antes do primeiro passo)
        self.historico_passos = []          # Limpa histórico de passos executados
        self.total_passos = 0               # Zera contador de passos totais
        
        # =============================================================================
        # RESET ESPECÍFICO DO ALGORITMO ROY (mais complexo)
        # =============================================================================
        # O algoritmo ROY tem estados internos mais complexos que precisam ser limpos adequadamente
        if self.algoritmo_roy_ativo:                        # Se ROY estiver ativo
            self.algoritmo_roy_ativo.resetar_algoritmo()    # Chama reset específico do ROY
        self.algoritmo_roy_ativo = None                     # Remove instância ativa do ROY
        self.passo_a_passo_ativo = False                    # Desativa modo passo-a-passo
        self.mensagem_passo = ""                            # Limpa mensagem explicativa atual

    def carregar_algoritmo(self, tipo):
        """
        CARREGADOR UNIVERSAL DE ALGORITMOS
        
        Este método centraliza o carregamento de todos os algoritmos:
        1. Faz reset completo de estados anteriores
        2. Carrega o algoritmo solicitado com validações
        3. Atualiza a visualização automaticamente
        4. Trata erros de forma elegante
        
        PARÂMETROS:
        - tipo: String identificando o algoritmo ('prim', 'bfs', 'dfs')
        
        VALIDAÇÕES: Verifica se o algoritmo é compatível com o tipo de grafo atual
        """
        try:
            # =============================================================================
            # PASSO 1: LIMPEZA COMPLETA DO ESTADO ANTERIOR
            # =============================================================================
            self.resetar_tudo()                     # Remove qualquer algoritmo anterior ativo
            
            # =============================================================================
            # PASSO 2: CARREGAMENTO CONDICIONAL DO ALGORITMO SOLICITADO
            # =============================================================================
            # Cada algoritmo tem requisitos específicos de tipo de grafo
            if tipo == 'prim' and not self.operacoes.grafo.dirigido:     # PRIM: apenas grafos não-dirigidos
                self.carregar_prim()                                     # Carrega algoritmo de Árvore Geradora Mínima
            elif tipo == 'bfs':                                          # BFS: ambos os tipos de grafo
                self.carregar_bfs()                                      # Carrega Busca em Largura
            elif tipo == 'dfs':                                          # DFS: ambos os tipos de grafo  
                self.carregar_dfs()                                      # Carrega Busca em Profundidade
                
            # =============================================================================
            # PASSO 3: ATUALIZAÇÃO VISUAL AUTOMÁTICA
            # =============================================================================
            self.atualizar_visualizacao()           # Redesenha o grafo com o algoritmo carregado
            
        except Exception as e:
            # =============================================================================
            # TRATAMENTO DE ERROS: Interface amigável ao usuário
            # =============================================================================
            root = tk.Tk()                          # Cria janela temporária para dialog
            root.withdraw()                         # Esconde a janela (apenas o dialog aparece)
            messagebox.showerror("Erro", f"Erro ao carregar algoritmo: {e}", parent=root)  # Mostra erro ao usuário
            root.destroy()                          # Limpa recursos da janela temporária

    def carregar_prim(self):
        """Carrega o algoritmo PRIM (apenas para grafos não dirigidos)"""
        root = tk.Tk()
        root.withdraw()
        
        if not self.operacoes.grafo.vertices:
            messagebox.showwarning("Aviso", "O grafo está vazio! Adicione vértices primeiro.", parent=root)
            root.destroy()
            return
        
        # Escolha do vértice inicial
        vertices_disponiveis = sorted(list(self.operacoes.grafo.vertices))
        vertice_inicial = simpledialog.askstring(
            "Algoritmo PRIM - Vértice Inicial",
            f"Vértices disponíveis: {', '.join(vertices_disponiveis)}\n\n"
            f"Digite o vértice para iniciar o algoritmo PRIM:",
            parent=root
        )
        
        root.destroy()
        
        if not vertice_inicial or vertice_inicial not in vertices_disponiveis:
            return
        
        self.algoritmo_ativo = AlgoritmoPrim(self.operacoes)
        self.tipo_algoritmo = 'prim'
        
        # Executa PRIM e converte para formato de passos
        arestas_agm, peso_total, historico = self.algoritmo_ativo.executar_prim(vertice_inicial, modo_silencioso=True)
        
        # Converte o histórico para formato de passos
        self.historico_passos = []
        
        # Passo inicial - apenas vértice inicial
        vertices_iniciais = {vertice_inicial}
        passo_inicial = {
            'tipo': 'prim',
            'vertice_atual': vertice_inicial,
            'aresta_atual': None,
            'vertices_visitados': vertices_iniciais.copy(),
            'arestas_arvore': [],
            'peso_acumulado': 0,
            'descricao': f"Iniciando PRIM a partir do vértice {vertice_inicial}"
        }
        self.historico_passos.append(passo_inicial)
        
        # Processa cada passo do histórico do PRIM
        for entrada in historico:
            if 'aresta_adicionada' in entrada:
                v_origem, v_destino, peso_aresta, id_aresta = entrada['aresta_adicionada']
                vertices_visitados = entrada['vertices_na_agm'].copy()
                arestas_acumuladas = [id_aresta for _, _, _, id_aresta in entrada['arestas_na_agm']]
                peso_acumulado = entrada['peso_acumulado']
                
                passo = {
                    'tipo': 'prim',
                    'vertice_atual': v_destino,
                    'aresta_atual': id_aresta,
                    'peso_aresta': peso_aresta,
                    'vertices_visitados': vertices_visitados,
                    'arestas_arvore': arestas_acumuladas,
                    'peso_acumulado': peso_acumulado,
                    'descricao': f"Adicionando aresta {v_origem}-{v_destino} (peso: {peso_aresta})"
                }
                self.historico_passos.append(passo)
        
        self.total_passos = len(self.historico_passos)

    def carregar_bfs(self):
        """Carrega o algoritmo BFS"""
        root = tk.Tk()
        root.withdraw()
        
        if not self.operacoes.grafo.vertices:
            messagebox.showwarning("Aviso", "O grafo está vazio! Adicione vértices primeiro.", parent=root)
            root.destroy()
            return
        
        vertices_disponiveis = sorted(list(self.operacoes.grafo.vertices))
        vertice_inicial = simpledialog.askstring(
            "Algoritmo BFS - Vértice Inicial",
            f"Vértices disponíveis: {', '.join(vertices_disponiveis)}\n\n"
            f"Digite o vértice para iniciar a busca BFS:",
            parent=root
        )
        
        root.destroy()
        
        if not vertice_inicial or vertice_inicial not in vertices_disponiveis:
            return
        
        self.algoritmo_ativo = AlgoritmoBFS(self.operacoes)
        self.tipo_algoritmo = 'bfs'
        
        # Executa BFS e converte para formato de passos
        arvore_bfs, ordem_visitacao, historico = self.algoritmo_ativo.executar_bfs(vertice_inicial, modo_silencioso=True)
        
        # Converte para formato de passos
        self.historico_passos = []
        vertices_visitados = set()
        arestas_acumuladas = []
        ordem_acumulada = []
        
        for i, vertice in enumerate(ordem_visitacao):
            vertices_visitados.add(vertice)
            ordem_acumulada.append(vertice)
            
            # Encontra a aresta que levou a este vértice
            aresta_atual = None
            if i > 0:
                # Procura a aresta na árvore BFS
                for v, w, aresta_id in arvore_bfs:
                    if (w == vertice and v in ordem_acumulada[:-1]) or (v == vertice and w in ordem_acumulada[:-1]):
                        aresta_atual = aresta_id
                        if aresta_atual not in arestas_acumuladas:
                            arestas_acumuladas.append(aresta_atual)
                        break
            
            passo = {
                'tipo': 'bfs',
                'vertice_atual': vertice,
                'aresta_atual': aresta_atual,
                'vertices_visitados': vertices_visitados.copy(),
                'arestas_arvore': arestas_acumuladas.copy(),
                'ordem_visitacao': ordem_acumulada.copy(),
                'descricao': f"Visitando vértice {vertice}" + (f" via aresta {aresta_atual}" if aresta_atual else " (inicial)")
            }
            self.historico_passos.append(passo)
        
        self.total_passos = len(self.historico_passos)

    def carregar_dfs(self):
        """Carrega o algoritmo DFS"""
        root = tk.Tk()
        root.withdraw()
        
        if not self.operacoes.grafo.vertices:
            messagebox.showwarning("Aviso", "O grafo está vazio! Adicione vértices primeiro.", parent=root)
            root.destroy()
            return
        
        vertices_disponiveis = sorted(list(self.operacoes.grafo.vertices))
        vertice_inicial = simpledialog.askstring(
            "Algoritmo DFS - Vértice Inicial",
            f"Vértices disponíveis: {', '.join(vertices_disponiveis)}\n\n"
            f"Digite o vértice para iniciar a busca DFS:",
            parent=root
        )
        
        root.destroy()
        
        if not vertice_inicial or vertice_inicial not in vertices_disponiveis:
            return
        
        self.algoritmo_ativo = AlgoritmoDFS(self.operacoes)
        self.tipo_algoritmo = 'dfs'
        
        # Executa DFS e converte para formato de passos
        arvore_dfs, ordem_visitacao, historico = self.algoritmo_ativo.executar_dfs(vertice_inicial, modo_silencioso=True)
        
        # Converte para formato de passos
        self.historico_passos = []
        vertices_visitados = set()
        arestas_acumuladas = []
        ordem_acumulada = []
        
        for i, vertice in enumerate(ordem_visitacao):
            vertices_visitados.add(vertice)
            ordem_acumulada.append(vertice)
            
            # Encontra a aresta que levou a este vértice
            aresta_atual = None
            if i > 0:
                # Procura a aresta na árvore DFS
                for v, w, aresta_id in arvore_dfs:
                    if (w == vertice and v in ordem_acumulada[:-1]) or (v == vertice and w in ordem_acumulada[:-1]):
                        aresta_atual = aresta_id
                        if aresta_atual not in arestas_acumuladas:
                            arestas_acumuladas.append(aresta_atual)
                        break
            
            passo = {
                'tipo': 'dfs',
                'vertice_atual': vertice,
                'aresta_atual': aresta_atual,
                'vertices_visitados': vertices_visitados.copy(),
                'arestas_arvore': arestas_acumuladas.copy(),
                'ordem_visitacao': ordem_acumulada.copy(),
                'descricao': f"Visitando vértice {vertice}" + (f" via aresta {aresta_atual}" if aresta_atual else " (inicial)")
            }
            self.historico_passos.append(passo)
        
        self.total_passos = len(self.historico_passos)

    # Métodos de controle passo a passo (navegação tradicional)
    def resetar_algoritmo(self, event):
        """
        RESET DO ALGORITMO ATIVO ATUAL
        
        Este método é universal e funciona com:
        1. Algoritmo ROY (grafos dirigidos)
        2. Algoritmos tradicionais (PRIM, BFS, DFS)
        
        AÇÕES EXECUTADAS:
        - Reseta passo atual para o início
        - Limpa estados específicos de cada tipo de algoritmo
        - Atualiza visualização para estado inicial
        """
        # =============================================================================
        # RESET UNIVERSAL: Volta para antes do primeiro passo
        # =============================================================================
        self.passo_atual = -1               # Índice -1 indica "antes do primeiro passo"
        
        # =============================================================================
        # RESET ESPECÍFICO DO ROY (algoritmo complexo)
        # =============================================================================
        if self.algoritmo_atual == 'roy':                   # Se ROY estiver ativo
            self.algoritmo_roy_ativo = None                 # Remove instância do algoritmo ROY
            self.passo_a_passo_ativo = False                # Desativa modo interativo
            self.mensagem_passo = ""                        # Limpa mensagem descritiva
            self.historico_passos = []                      # Limpa histórico de passos executados
            self.algoritmo_atual = None                     # Remove identificação de algoritmo ativo
            self.vertice_inicial_roy = None                 # Remove vértice inicial escolhido
        
        # =============================================================================
        # RESET DE ALGORITMOS TRADICIONAIS (PRIM, BFS, DFS)
        # =============================================================================
        if hasattr(self, 'algoritmo_ativo'):               # Se existir algoritmo tradicional ativo
            self.algoritmo_ativo = None                     # Remove a instância do algoritmo
        if hasattr(self, 'tipo_algoritmo'):                # Se existir tipo de algoritmo definido
            self.tipo_algoritmo = None                      # Remove identificação do tipo
        
        # =============================================================================
        # ATUALIZAÇÃO VISUAL: Mostra estado inicial limpo
        # =============================================================================
        self.atualizar_visualizacao()                      # Redesenha grafo sem algoritmo ativo

    def passo_anterior(self, event):
        """
        NAVEGAÇÃO PARA PASSO ANTERIOR
        
        Permite retroceder na execução do algoritmo ativo:
        1. Funciona com algoritmos ROY e tradicionais
        2. Valida se existem passos anteriores
        3. Atualiza visualização automaticamente
        
        LÓGICA: Decrementa índice atual e redesenha o estado
        """
        # =============================================================================
        # VALIDAÇÃO: Só permite retroceder se houver passos anteriores
        # =============================================================================
        if self.passo_atual > 0:                           # Se não estivermos no primeiro passo
            self.passo_atual -= 1                          # Retrocede um passo
            self.atualizar_visualizacao()                  # Mostra o estado anterior

    def proximo_passo(self, event):
        """
        NAVEGAÇÃO PARA PRÓXIMO PASSO
        
        Permite avançar na execução do algoritmo ativo:
        1. Trata ROY e algoritmos tradicionais diferentemente
        2. Valida se existem passos seguintes
        3. Atualiza visualização automaticamente
        
        LÓGICA: Incrementa índice atual e redesenha o estado
        """
        # =============================================================================
        # TRATAMENTO ESPECÍFICO PARA ROY
        # =============================================================================
        if self.algoritmo_atual == 'roy' and self.historico_passos:    # Se ROY estiver ativo com histórico
            if self.passo_atual < len(self.historico_passos) - 1:      # Se não estivermos no último passo
                self.passo_atual += 1                                  # Avança um passo
                self.atualizar_visualizacao()                          # Mostra próximo estado
        # =============================================================================
        # TRATAMENTO PARA ALGORITMOS TRADICIONAIS
        # =============================================================================        
        elif self.passo_atual < self.total_passos - 1:                 # Se há próximo passo nos tradicionais
            self.passo_atual += 1                                      # Avança um passo
            self.atualizar_visualizacao()                              # Mostra próximo estado

    def ir_para_final(self, event):
        """
        NAVEGAÇÃO DIRETA PARA O PASSO FINAL
        
        Salta diretamente para o último passo do algoritmo:
        1. Funciona com todos os tipos de algoritmo
        2. Mostra resultado final instantaneamente
        3. Útil para ver resultado rápido após análise passo-a-passo
        
        LÓGICA: Define índice como último passo válido e atualiza
        """
        # =============================================================================
        # VALIDAÇÃO E SALTO PARA O FINAL
        # =============================================================================
        if self.historico_passos:                                      # Se existe histórico de passos
            self.passo_atual = self.total_passos - 1                   # Define como último passo válido
            self.atualizar_visualizacao()                              # Mostra estado final completo

    # Métodos específicos do Roy passo a passo
    def iniciar_roy_passo_a_passo(self, event):
        """Inicia o algoritmo de Roy em modo passo a passo"""
        if not self.operacoes.grafo.vertices:
            root = tk.Tk()
            root.withdraw()
            messagebox.showwarning("Aviso", "O grafo está vazio! Adicione vértices primeiro.", parent=root)
            root.destroy()
            return
        
        try:
            # Pergunta qual vértice inicial
            vertices_disponiveis = sorted(list(self.operacoes.grafo.vertices))
            
            root = tk.Tk()
            root.withdraw()
            vertice_inicial = simpledialog.askstring(
                "Escolha do Vértice Inicial",
                f"Vértices disponíveis: {', '.join(vertices_disponiveis)}\n\n"
                f"Digite o vértice para iniciar o Algoritmo de Roy\n"
                f"(ou deixe vazio para escolha automática):",
                parent=root
            )
            root.destroy()
            
            if vertice_inicial is None:  # Usuário cancelou
                return
            
            # Validação do vértice
            if vertice_inicial.strip() == "":
                vertice_inicial = None  # Escolha automática
            else:
                vertice_inicial = vertice_inicial.strip()
                if vertice_inicial not in vertices_disponiveis:
                    root = tk.Tk()
                    root.withdraw()
                    messagebox.showerror("Erro", f"Vértice '{vertice_inicial}' não existe!", parent=root)
                    root.destroy()
                    return
            
            # Cria instância do algoritmo e gera todos os passos
            self.algoritmo_roy_ativo = AlgoritmoRoy(self.operacoes)
            self.vertice_inicial_roy = vertice_inicial  # Armazena para recreação
            if vertice_inicial:
                self.algoritmo_roy_ativo.definir_vertice_inicial(vertice_inicial)
            
            # Gera todos os passos do Roy
            self.historico_passos = []
            self.passo_atual = 0
            self.algoritmo_atual = 'roy'
            self.passo_a_passo_ativo = True
            
            # Gerar todos os passos
            try:
                passos_roy = []
                if vertice_inicial:
                    passos_roy.append(f"Algoritmo iniciado com vértice '{vertice_inicial}'")
                else:
                    passos_roy.append("Algoritmo iniciado com escolha automática")
                
                finalizado = False
                while not finalizado:
                    mensagem_passo, finalizado = self.algoritmo_roy_ativo.executar_proximo_passo()
                    if mensagem_passo:
                        passos_roy.append(mensagem_passo)
                
                # Adiciona resultado final
                componentes = self.algoritmo_roy_ativo.obter_componentes_finais()
                relatorio_final = f"=== FINALIZADO ===\nComponentes: {len(componentes)}\n"
                for i, comp in enumerate(componentes, 1):
                    relatorio_final += f"C{i}: {sorted(comp)}\n"
                if len(componentes) == 1:
                    relatorio_final += "\nGrafo É fortemente conexo"
                else:
                    relatorio_final += "\nGrafo NÃO é fortemente conexo"
                passos_roy.append(relatorio_final)
                
                self.historico_passos = passos_roy
                self.total_passos = len(passos_roy)
                
                # Reinicia o algoritmo para visualização passo a passo
                self.algoritmo_roy_ativo = AlgoritmoRoy(self.operacoes)
                if vertice_inicial:
                    self.algoritmo_roy_ativo.definir_vertice_inicial(vertice_inicial)
                
                self.atualizar_visualizacao()
                
            except Exception as e:
                root = tk.Tk()
                root.withdraw()
                messagebox.showerror("Erro", f"Erro ao processar algoritmo: {e}", parent=root)
                root.destroy()
            
        except Exception as e:
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("Erro", f"Erro ao iniciar algoritmo: {e}", parent=root)
            root.destroy()

    def visualizar_estado_inicial(self, destacar_node=None):
        """Visualiza o estado inicial do algoritmo - Baseado no interface_passo_a_passo.py"""
        if self.operacoes.grafo.dirigido:
            self.visualizar_grafo_dirigido_inicial(destacar_node)
        else:
            self.visualizar_grafo_nao_dirigido_inicial(destacar_node)
    
    def visualizar_estado_final(self, destacar_node=None):
        """Visualiza o estado final do algoritmo - Baseado no interface_passo_a_passo.py"""
        if not self.historico_passos:
            return
            
        ultimo_passo = self.historico_passos[-1]
        self.visualizar_passo_tradicional(ultimo_passo, destacar_node)
        
        # Atualiza título para mostrar que está completo com informações específicas
        algoritmo_nome = ultimo_passo['tipo'].upper()
        
        if ultimo_passo['tipo'] == 'prim':
            # Informações específicas do PRIM
            peso_total = ultimo_passo.get('peso_acumulado', 0)
            total_arestas_agm = len(ultimo_passo.get('arestas_arvore', []))
            total_arestas_grafo = len(self.operacoes.grafo.arestas)
            
            titulo = f"Árvore Geradora Mínima (Prim) - Peso Total: {peso_total}\nAGM: {total_arestas_agm} arestas de {total_arestas_grafo} totais - Arraste os vértices para reorganizar"
            
        elif 'ordem_visitacao' in ultimo_passo:
            ordem = ' → '.join(ultimo_passo['ordem_visitacao'])
            titulo = f"{algoritmo_nome} Completo!\nOrdem final: {ordem}"
        else:
            titulo = f"{algoritmo_nome} Completo!"
        
        self.definir_titulo_padronizado(titulo)

    def definir_titulo_padronizado(self, titulo):
        """
        FUNÇÃO AUXILIAR: PADRONIZAÇÃO DE TÍTULOS
        
        Centraliza a formatação de títulos para:
        1. Manter consistência visual em todo o sistema
        2. Facilitar mudanças futuras de estilo
        3. Usar as constantes de classe definidas
        
        BENEFÍCIO: Código DRY (Don't Repeat Yourself)
        """
        plt.title(titulo, fontsize=self.FONTE_TITULO, fontweight='bold', pad=20)

    def configurar_plot_padrao(self):
        """
        FUNÇÃO AUXILIAR: CONFIGURAÇÃO PADRÃO DO PLOT
        
        Centraliza configurações visuais:
        1. Remove eixos para foco no grafo
        2. Define limites consistentes
        3. Mantém proporção adequada
        
        IMPORTANTE: Garante que todos os grafos tenham a mesma aparência base
        """
        plt.axis('off')        # Remove eixos para melhor visualização
        plt.xlim(-5, 5)        # Limite horizontal padronizado
        plt.ylim(-4, 4)        # Limite vertical padronizado

    def mostrar_erro(self, mensagem):
        """
        FUNÇÃO AUXILIAR: EXIBIÇÃO PADRONIZADA DE ERROS
        
        Centraliza tratamento de erros:
        1. Cria janela Tkinter se necessário
        2. Exibe mensagem formatada
        3. Mantém consistência nas mensagens
        """
        root = tk._default_root or tk.Tk()
        root.withdraw()  # Esconde janela principal do Tkinter
        messagebox.showerror("Erro", mensagem, parent=root)

    def desenhar_vertice_padrao(self, node, destacar_node=None, cor_personalizada=None, edge_color_personalizada=None):
        """
        FUNÇÃO AUXILIAR: DESENHO PADRONIZADO DE VÉRTICES
        
        Centraliza o desenho de vértices com:
        1. Lógica de destaque (tamanho e cor diferentes)
        2. Cores personalizadas quando necessário
        3. Configurações consistentes de fonte e tamanho
        
        PARÂMETROS:
        - node: vértice a ser desenhado
        - destacar_node: vértice que deve ser destacado visualmente
        - cor_personalizada: cor especial para este vértice
        - edge_color_personalizada: cor especial para a borda
        """
        x, y = self.operacoes.posicoes[node]
        
        # Configurações baseadas no destaque
        if node == destacar_node:
            cor = 'orange'
            tamanho = self.TAMANHO_DESTACADO
            borda = 'red'
            largura_borda = self.LARGURA_BORDA_DESTACADA
        else:
            cor = cor_personalizada or ('lightcoral' if self.operacoes.grafo.dirigido else 'lightblue')
            tamanho = self.TAMANHO_NORMAL
            borda = edge_color_personalizada or ('darkblue' if self.operacoes.grafo.dirigido else 'darkgreen')
            largura_borda = self.LARGURA_BORDA_NORMAL
        
        plt.scatter(x, y, s=tamanho, c=cor, edgecolors=borda, linewidths=largura_borda, zorder=5)
        plt.text(x, y, node, fontsize=self.FONTE_VERTICE, fontweight='bold', 
                color='black', ha='center', va='center', zorder=6)

    def validar_vertice_existe(self, vertice):
        """Valida se um vértice existe no grafo"""
        return vertice in self.operacoes.grafo.vertices

    def desenhar_todos_vertices(self, destacar_node=None, cor_personalizada=None, edge_color_personalizada=None):
        """Função auxiliar para desenhar todos os vértices do grafo"""
        for node in self.operacoes.grafo.vertices:
            self.desenhar_vertice_padrao(node, destacar_node, cor_personalizada, edge_color_personalizada)

    def atualizar_visualizacao(self, destacar_node=None):
        """
        MÉTODO CENTRAL DE ATUALIZAÇÃO VISUAL
        
        Este é o CORAÇÃO DO SISTEMA de visualização:
        1. Decide qual tipo de visualização mostrar baseado no estado atual
        2. Coordena a apresentação de algoritmos ativos vs. grafo base
        3. Gerencia a navegação passo-a-passo de forma unificada
        4. Força redesenho da interface matplotlib
        
        LÓGICA DE DECISÃO:
        - ROY ativo: usa sistema específico de navegação do ROY  
        - Algoritmo tradicional ativo: usa navegação passo-a-passo padrão
        - Sem algoritmo: mostra grafo base simples
        
        PARÂMETROS:
        - destacar_node: Vértice para destacar visualmente (opcional)
        """
        # =============================================================================
        # PASSO 1: LIMPEZA DA ÁREA DE DESENHO
        # =============================================================================
        self.ax.clear()                     # Remove todos os elementos visuais anteriores
        plt.sca(self.ax)                    # Define eixo atual para desenho subsequente
        
        # =============================================================================
        # PASSO 2: LÓGICA DE VISUALIZAÇÃO BASEADA NO ESTADO ATUAL
        # =============================================================================
        if self.algoritmo_atual == 'roy' and self.historico_passos:
            # CASO 1: ALGORITMO ROY ATIVO COM HISTÓRICO
            # Roy tem visualização especial por ser mais complexo
            self.visualizar_roy_com_navegacao_unificada(destacar_node)
            
        elif self.tipo_algoritmo and self.passo_atual >= 0 and self.historico_passos:
            # CASO 2: ALGORITMOS TRADICIONAIS (PRIM, BFS, DFS) ATIVOS
            if self.passo_atual < len(self.historico_passos) - 1:
                # SUBCASO 2A: PASSOS INTERMEDIÁRIOS - mostra progresso passo-a-passo
                passo = self.historico_passos[self.passo_atual]         # Pega dados do passo atual
                self.visualizar_passo_tradicional(passo, destacar_node) # Visualiza com cores específicas
            elif self.passo_atual < len(self.historico_passos):
                # SUBCASO 2B: ÚLTIMO PASSO VÁLIDO - mostra estado final completo
                self.visualizar_estado_final(destacar_node)            # Mostra resultado completo do algoritmo
            else:
                # SUBCASO 2C: ALÉM DO ÚLTIMO PASSO - também mostra estado final
                self.visualizar_estado_final(destacar_node)            # Mantém resultado final visível
                
        elif self.tipo_algoritmo and self.passo_atual == -1:
            # CASO 3: ALGORITMO CARREGADO MAS NO ESTADO INICIAL
            # Estado "antes do primeiro passo" - mostra grafo preparado para execução
            self.visualizar_estado_inicial(destacar_node)              # Grafo básico com preparação visual
        else:
            # CASO 4: NENHUM ALGORITMO ATIVO
            # Estado padrão - apenas o grafo base sem algoritmos
            self.visualizar_grafo_inicial(destacar_node)               # Visualização simples e limpa
        
        # =============================================================================
        # PASSO 3: FORÇA REDESENHO NA INTERFACE
        # =============================================================================
        self.fig.canvas.draw()              # Atualiza a tela com as mudanças visuais

    def desenhar_aresta_dirigida(self, v, w, peso, cor='darkblue', linewidth=2, alpha=0.8, zorder=2, todas_arestas=None, mostrar_peso=True):
        """
        Desenha uma aresta dirigida com setas, considerando arestas bidirecionais
        """
        x0, y0 = self.operacoes.posicoes[v]
        x1, y1 = self.operacoes.posicoes[w]
        
        # Se não forneceu todas_arestas, coleta elas
        if todas_arestas is None:
            todas_arestas = list(self.operacoes.grafo.get_arestas())
        
        # Verifica se existe aresta na direção oposta
        existe_oposta = any((w2, v2, _) for (v2, w2, _) in todas_arestas if v2 == w and w2 == v)
        
        # Calcula vetor direção
        dx = x1 - x0
        dy = y1 - y0
        length = np.sqrt(dx**2 + dy**2)
        
        if length > 0:
            dx_norm = dx / length
            dy_norm = dy / length
            
            if existe_oposta:
                # Arcos bidirecionais: um reto, outro curvo
                if v < w:  # Primeiro alfabeticamente fica reto
                    margin = 0.25
                    x0_adj = x0 + dx_norm * margin
                    y0_adj = y0 + dy_norm * margin
                    x1_adj = x1 - dx_norm * margin
                    y1_adj = y1 - dy_norm * margin
                    
                    plt.plot([x0_adj, x1_adj], [y0_adj, y1_adj], 
                           color=cor, linewidth=linewidth, alpha=alpha, zorder=zorder)
                    plt.annotate('', xy=(x1_adj, y1_adj), xytext=(x0_adj, y0_adj),
                               arrowprops=dict(arrowstyle='->', color=cor, lw=linewidth))
                    
                    peso_x, peso_y = (x0 + x1) / 2, (y0 + y1) / 2
                else:  # Segundo alfabeticamente fica curvo
                    perp_x = -dy_norm * 0.4
                    perp_y = dx_norm * 0.4
                    
                    mid_x = (x0 + x1) / 2 + perp_x
                    mid_y = (y0 + y1) / 2 + perp_y
                    
                    margin = 0.25
                    x0_adj = x0 + dx_norm * margin
                    y0_adj = y0 + dy_norm * margin
                    x1_adj = x1 - dx_norm * margin
                    y1_adj = y1 - dy_norm * margin
                    
                    t = np.linspace(0, 1, 30)
                    curve_x = (1-t)**2 * x0_adj + 2*(1-t)*t * mid_x + t**2 * x1_adj
                    curve_y = (1-t)**2 * y0_adj + 2*(1-t)*t * mid_y + t**2 * y1_adj
                    
                    plt.plot(curve_x, curve_y, color=cor, linewidth=linewidth, alpha=alpha, zorder=zorder)
                    
                    if len(curve_x) >= 5:
                        plt.annotate('', xy=(curve_x[-1], curve_y[-1]), 
                                   xytext=(curve_x[-5], curve_y[-5]),
                                   arrowprops=dict(arrowstyle='->', color=cor, lw=linewidth))
                    
                    peso_x, peso_y = mid_x, mid_y
            else:
                # Arco único
                margin = 0.25
                x0_adj = x0 + dx_norm * margin
                y0_adj = y0 + dy_norm * margin
                x1_adj = x1 - dx_norm * margin
                y1_adj = y1 - dy_norm * margin
                
                plt.plot([x0_adj, x1_adj], [y0_adj, y1_adj], 
                       color=cor, linewidth=linewidth, alpha=alpha, zorder=zorder)
                plt.annotate('', xy=(x1_adj, y1_adj), xytext=(x0_adj, y0_adj),
                           arrowprops=dict(arrowstyle='->', color=cor, lw=linewidth))
                
                peso_x, peso_y = (x0 + x1) / 2, (y0 + y1) / 2
            
            # Desenha peso da aresta (só se solicitado)
            if mostrar_peso:
                plt.text(peso_x, peso_y, str(peso), fontsize=10, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.2', facecolor='yellow', alpha=0.8),
                        ha='center', va='center', zorder=4)

    def visualizar_grafo_nao_dirigido_inicial(self, destacar_node=None):
        """
        VISUALIZAÇÃO DE GRAFO NÃO DIRIGIDO - ESTADO INICIAL
        
        Este método é CRUCIAL para apresentação pois:
        1. Mostra o estado inicial antes da execução dos algoritmos
        2. Usa cores e estilos padronizados para clareza visual
        3. Destaca vértices específicos quando necessário
        4. Posiciona pesos das arestas de forma legível
        
        DETALHES TÉCNICOS:
        - Arestas azuis com transparência para não ofuscar vértices
        - Pesos em caixas amarelas para máxima visibilidade
        - Vértices em azul claro para contraste adequado
        """
        # DESENHO DAS ARESTAS: Primeira camada visual (zorder=2)
        for (v, w, peso) in self.operacoes.grafo.get_arestas():
            x0, y0 = self.operacoes.posicoes[v]  # Posição do vértice origem
            x1, y1 = self.operacoes.posicoes[w]  # Posição do vértice destino
            
            # Linha da aresta: azul com transparência para suavidade visual
            plt.plot([x0, x1], [y0, y1], color='blue', linewidth=2, alpha=0.7, zorder=2)
            
            # PESO DA ARESTA: Posicionado no meio da aresta
            px, py = (x0 + x1) / 2, (y0 + y1) / 2  # Ponto médio
            plt.text(px, py, str(peso), fontsize=10, fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.2', facecolor='yellow', alpha=0.8),
                    ha='center', va='center', zorder=3)  # zorder=3 para ficar sobre arestas

        # DESENHO DOS VÉRTICES: Usando função auxiliar padronizada (zorder mais alto)
        self.desenhar_todos_vertices(destacar_node, cor_personalizada='lightblue', edge_color_personalizada='black')

        # TÍTULO DINÂMICO: Mostra qual algoritmo está sendo usado
        algoritmo_nome = self.tipo_algoritmo.upper() if self.tipo_algoritmo else "SISTEMA"
        plt.title(f"Estado Inicial - Algoritmo {algoritmo_nome}\nUse os botões para navegar pelos passos", 
                 fontsize=14, fontweight='bold', pad=20)
        
        # CONFIGURAÇÃO PADRÃO: Eixos, grid, limites, etc.
        self.configurar_plot_padrao()
    
    def visualizar_grafo_dirigido_inicial(self, destacar_node=None):
        """
        VISUALIZAÇÃO DE GRAFO DIRIGIDO - ESTADO INICIAL
        
        Especializada para grafos dirigidos com:
        1. Setas direcionais claras
        2. Tratamento de grafos vazios
        3. Layout otimizado para visualização de direções
        """
        if not self.operacoes.grafo.vertices:
            plt.title("Grafo Dirigido Vazio - Use os botões para adicionar vértices e arcos", 
                     fontsize=14, fontweight='bold', pad=20)
            plt.axis('off')
            plt.xlim(-5, 5)
            plt.ylim(-4, 4)
            return

        # Coleta TODAS as arestas
        todas_arestas = list(self.operacoes.grafo.get_arestas())
        
        # Para cada aresta, desenha individualmente com setas
        for i, (v, w, peso) in enumerate(todas_arestas):
            x0, y0 = self.operacoes.posicoes[v]
            x1, y1 = self.operacoes.posicoes[w]
            
            # Verifica se existe aresta na direção oposta
            existe_oposta = any((w2, v2, _) for (v2, w2, _) in todas_arestas if v2 == w and w2 == v)
            
            # Calcula vetor direção
            dx = x1 - x0
            dy = y1 - y0
            length = np.sqrt(dx**2 + dy**2)
            
            if length > 0:
                dx_norm = dx / length
                dy_norm = dy / length
                
                if existe_oposta:
                    # Arcos bidirecionais: um reto, outro curvo
                    if v < w:  # Primeiro alfabeticamente fica reto
                        margin = 0.25
                        x0_adj = x0 + dx_norm * margin
                        y0_adj = y0 + dy_norm * margin
                        x1_adj = x1 - dx_norm * margin
                        y1_adj = y1 - dy_norm * margin
                        
                        plt.plot([x0_adj, x1_adj], [y0_adj, y1_adj], 
                               color='darkblue', linewidth=2, alpha=0.8)
                        plt.annotate('', xy=(x1_adj, y1_adj), xytext=(x0_adj, y0_adj),
                                   arrowprops=dict(arrowstyle='->', color='darkblue', lw=2))
                        
                        peso_x, peso_y = (x0 + x1) / 2, (y0 + y1) / 2
                    else:  # Segundo alfabeticamente fica curvo
                        perp_x = -dy_norm * 0.4
                        perp_y = dx_norm * 0.4
                        
                        mid_x = (x0 + x1) / 2 + perp_x
                        mid_y = (y0 + y1) / 2 + perp_y
                        
                        margin = 0.25
                        x0_adj = x0 + dx_norm * margin
                        y0_adj = y0 + dy_norm * margin
                        x1_adj = x1 - dx_norm * margin
                        y1_adj = y1 - dy_norm * margin
                        
                        t = np.linspace(0, 1, 30)
                        curve_x = (1-t)**2 * x0_adj + 2*(1-t)*t * mid_x + t**2 * x1_adj
                        curve_y = (1-t)**2 * y0_adj + 2*(1-t)*t * mid_y + t**2 * y1_adj
                        
                        plt.plot(curve_x, curve_y, color='darkgreen', linewidth=2, alpha=0.8)
                        
                        if len(curve_x) >= 5:
                            plt.annotate('', xy=(curve_x[-1], curve_y[-1]), 
                                       xytext=(curve_x[-5], curve_y[-5]),
                                       arrowprops=dict(arrowstyle='->', color='darkgreen', lw=2))
                        
                        peso_x, peso_y = mid_x, mid_y
                else:
                    # Arco único
                    margin = 0.25
                    x0_adj = x0 + dx_norm * margin
                    y0_adj = y0 + dy_norm * margin
                    x1_adj = x1 - dx_norm * margin
                    y1_adj = y1 - dy_norm * margin
                    
                    plt.plot([x0_adj, x1_adj], [y0_adj, y1_adj], 
                           color='darkblue', linewidth=2, alpha=0.8)
                    plt.annotate('', xy=(x1_adj, y1_adj), xytext=(x0_adj, y0_adj),
                               arrowprops=dict(arrowstyle='->', color='darkblue', lw=2))
                    
                    peso_x, peso_y = (x0 + x1) / 2, (y0 + y1) / 2
                
                # Peso da aresta
                plt.text(peso_x, peso_y, str(peso), fontsize=10, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.2', facecolor='yellow', 
                                alpha=0.9, edgecolor='black'),
                        ha='center', va='center', zorder=5)

        # Desenha vértices por último (para ficarem em cima)
        for node in self.operacoes.grafo.vertices:
            x, y = self.operacoes.posicoes[node]
            cor = 'orange' if node == destacar_node else 'lightcoral'
            tamanho = 1200 if node == destacar_node else 1000
            
            plt.scatter(x, y, s=tamanho, c=cor, edgecolors='darkred', linewidths=2, zorder=10)
            plt.text(x, y, node, fontsize=12, fontweight='bold', 
                    color='black', ha='center', va='center', zorder=11)

        algoritmo_nome = self.tipo_algoritmo.upper() if self.tipo_algoritmo else "SISTEMA"
        plt.title(f"Grafo Dirigido - {algoritmo_nome}\n"
                 f"Vértices: {self.operacoes.contar_vertices()}, Arcos: {self.operacoes.contar_arestas()}", 
                 fontsize=14, fontweight='bold', pad=20)
        
        # Legenda
        legenda = [
            mpatches.Patch(color='lightcoral', label='Vértices'),
            mpatches.Patch(color='darkblue', label='Arcos direcionais'),
            mpatches.Patch(color='darkgreen', label='Arcos bidirecionais')
        ]
        plt.legend(handles=legenda, loc='upper left', bbox_to_anchor=(0, 1), fontsize=9)
        self.configurar_plot_padrao()

    def visualizar_grafo_inicial(self, destacar_node=None):
        """Visualiza o grafo no estado inicial - sem algoritmo carregado"""
        if not self.operacoes.grafo.vertices:
            tipo_grafo = "Dirigido" if self.operacoes.grafo.dirigido else "Não Dirigido"
            plt.title(f"Grafo {tipo_grafo} Vazio\nUse os botões para adicionar vértices e arestas", 
                     fontsize=14, fontweight='bold', pad=20)
            plt.axis('off')
            plt.xlim(-5, 5)
            plt.ylim(-4, 4)
            return
        
        # Visualização baseada no tipo de grafo
        if self.operacoes.grafo.dirigido:
            self.visualizar_grafo_dirigido(destacar_node, titulo_extra="")
        else:
            self.visualizar_grafo_nao_dirigido(destacar_node, titulo_extra="")

    def visualizar_grafo_dirigido(self, destacar_node=None, titulo_extra=""):
        """Visualiza grafo dirigido OTIMIZADO - usa função auxiliar para evitar código duplicado"""
        if not self.operacoes.grafo.vertices:
            titulo_base = "Grafo Dirigido Vazio - Use os botões para adicionar vértices e arcos"
            titulo_completo = f"{titulo_extra}\n{titulo_base}" if titulo_extra else titulo_base
            plt.title(titulo_completo, fontsize=14, fontweight='bold', pad=20)
            plt.axis('off')
            plt.xlim(-5, 5)
            plt.ylim(-4, 4)
            return

        # USA A FUNÇÃO AUXILIAR - elimina ~80 linhas de código duplicado
        todas_arestas = list(self.operacoes.grafo.get_arestas())
        for (v, w, peso) in todas_arestas:
            self.desenhar_aresta_dirigida(v, w, peso, cor='darkblue', linewidth=2, alpha=0.8, zorder=2, todas_arestas=todas_arestas)

        # Desenha vértices usando função auxiliar
        self.desenhar_todos_vertices(destacar_node, cor_personalizada='lightcoral', edge_color_personalizada='darkblue')

        # Título
        titulo_base = f"Grafo Dirigido - Arraste os vértices para reorganizar\n" \
                     f"Vértices: {self.operacoes.contar_vertices()}, Arcos: {self.operacoes.contar_arestas()}"
        titulo_completo = f"{titulo_extra}\n{titulo_base}" if titulo_extra else titulo_base
        plt.title(titulo_completo, fontsize=14, fontweight='bold', pad=20)
        
        plt.axis('off')
        plt.xlim(-5, 5)
        plt.ylim(-4, 4)

    def visualizar_grafo_nao_dirigido(self, destacar_node=None, titulo_extra=""):
        """Visualiza grafo não dirigido sem setas - Baseado no interface_passo_a_passo.py"""
        # Desenha arestas
        for (v, w, peso) in self.operacoes.grafo.get_arestas():
            x0, y0 = self.operacoes.posicoes[v]
            x1, y1 = self.operacoes.posicoes[w]
            plt.plot([x0, x1], [y0, y1], color='gray', linewidth=2, alpha=0.7, zorder=1)
            
            # Peso da aresta
            px, py = (x0 + x1) / 2, (y0 + y1) / 2
            plt.text(px, py, str(peso), fontsize=10, 
                    bbox=dict(boxstyle='round,pad=0.2', facecolor='yellow', alpha=0.8),
                    ha='center', va='center', zorder=2)
        
        # Desenha vértices usando função auxiliar
        self.desenhar_todos_vertices(destacar_node, cor_personalizada='lightblue', edge_color_personalizada='darkblue')
        
        titulo_base = f"Grafo Não Dirigido - Arraste os vértices para reorganizar\n" \
                     f"Vértices: {self.operacoes.contar_vertices()}, Arestas: {self.operacoes.contar_arestas()}"
        titulo_completo = f"{titulo_extra}\n{titulo_base}" if titulo_extra else titulo_base
        plt.title(titulo_completo, fontsize=14, fontweight='bold', pad=20)
        
        plt.axis('off')
        plt.xlim(-5, 5)
        plt.ylim(-4, 4)

    def visualizar_passo_tradicional(self, passo, destacar_node=None):
        """Visualiza passo tradicional (PRIM, BFS, DFS)"""
        vertices_visitados = passo['vertices_visitados']
        arestas_arvore = passo['arestas_arvore']
        aresta_atual = passo.get('aresta_atual')
        
        # Define cores baseadas no algoritmo
        if passo['tipo'] == 'prim':
            cor_aresta = 'green'
            cor_vertice = 'lightgreen'
            titulo_algo = 'Algoritmo PRIM'
        elif passo['tipo'] == 'bfs':
            cor_aresta = 'blue'
            cor_vertice = 'lightblue'
            titulo_algo = 'Algoritmo BFS'
        elif passo['tipo'] == 'dfs':
            cor_aresta = 'red'
            cor_vertice = 'lightcoral'
            titulo_algo = 'Algoritmo DFS'
        
        # Desenha todas as arestas em cinza
        todas_arestas = list(self.operacoes.grafo.get_arestas())
        
        if self.operacoes.grafo.dirigido:
            # Para grafo dirigido, desenha arestas com setas (igual ao Roy)
            for (v, w, peso) in todas_arestas:
                self.desenhar_aresta_dirigida(v, w, peso, cor='lightgray', linewidth=1, alpha=0.3, zorder=1, todas_arestas=todas_arestas)
        else:
            # Para grafo não dirigido, desenha arestas simples
            for (v, w, peso) in todas_arestas:
                x0, y0 = self.operacoes.posicoes[v]
                x1, y1 = self.operacoes.posicoes[w]
                plt.plot([x0, x1], [y0, y1], color='lightgray', linewidth=1, alpha=0.3, zorder=1)
                
                px, py = (x0 + x1) / 2, (y0 + y1) / 2
                plt.text(px, py, str(peso), fontsize=10, fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.2', facecolor='yellow', alpha=0.8),
                        ha='center', va='center', zorder=4)
        
        # Desenha arestas da árvore
        for aresta_id in arestas_arvore:
            if aresta_id in self.operacoes.grafo.arestas:
                v, w, peso = self.operacoes.grafo.arestas[aresta_id]
                largura = 6 if aresta_id == aresta_atual else 4
                
                if self.operacoes.grafo.dirigido:
                    # Para grafo dirigido, usa setas (igual ao Roy)
                    self.desenhar_aresta_dirigida(v, w, peso, cor=cor_aresta, linewidth=largura, alpha=0.9, zorder=3, todas_arestas=todas_arestas)
                else:
                    # Para grafo não dirigido, linha simples
                    x0, y0 = self.operacoes.posicoes[v]
                    x1, y1 = self.operacoes.posicoes[w]
                    plt.plot([x0, x1], [y0, y1], color=cor_aresta, linewidth=largura, alpha=0.9, zorder=3)
        
        # Desenha vértices
        for vertice in self.operacoes.grafo.vertices:
            x, y = self.operacoes.posicoes[vertice]
            
            if vertice == destacar_node:
                tamanho = 1400
                cor = 'orange'
                borda = 'black'
                largura_borda = 4
            elif vertice in vertices_visitados:
                tamanho = 1200
                cor = cor_vertice
                borda = 'darkgreen' if passo['tipo'] == 'prim' else 'darkblue' if passo['tipo'] == 'bfs' else 'darkred'
                largura_borda = 3
            else:
                tamanho = 800
                cor = 'lightgray'
                borda = 'black'
                largura_borda = 2
            
            plt.scatter(x, y, s=tamanho, c=cor, edgecolors=borda, 
                       linewidths=largura_borda, zorder=5)
            plt.text(x, y, vertice, fontsize=12, fontweight='bold', 
                    color='black', ha='center', va='center', zorder=6)
        
        # Título com informações do passo
        titulo = f"{titulo_algo} - Passo {self.passo_atual + 1}/{self.total_passos}\n"
        titulo += f"{passo['descricao']}"
        
        self.definir_titulo_padronizado(titulo)
        self.configurar_plot_padrao()

    # MÉTODO visualizar_roy_passo_a_passo REMOVIDO - era redundante com visualizar_roy_com_navegacao_unificada
    # Economizou ~40 linhas de código duplicado
    
    def visualizar_roy_com_navegacao_unificada(self, destacar_node=None):
        """Visualiza o Roy usando o sistema de navegação unificado"""
        if not self.historico_passos or self.passo_atual >= len(self.historico_passos):
            self.visualizar_grafo_inicial(destacar_node)
            return
        
        # Executa os passos até o passo atual
        algoritmo_temp = AlgoritmoRoy(self.operacoes)
        if hasattr(self, 'vertice_inicial_roy') and self.vertice_inicial_roy:
            algoritmo_temp.definir_vertice_inicial(self.vertice_inicial_roy)
        
        # Executa os passos necessários
        for i in range(self.passo_atual):
            try:
                algoritmo_temp.executar_proximo_passo()
            except:
                break
        
        estado = algoritmo_temp.obter_estado_atual()
        mensagem = self.historico_passos[self.passo_atual] if self.passo_atual < len(self.historico_passos) else ""
        
        # Visualiza o estado
        if estado:
            self.visualizar_grafo_com_estado_roy(estado, destacar_node)
        else:
            self.visualizar_grafo_inicial(destacar_node)
        
        # Mostra a mensagem do passo atual
        if mensagem:
            self.ax.text(0.02, 0.02, mensagem, transform=self.ax.transAxes, 
                        fontsize=10, verticalalignment='bottom', 
                        bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))

    def visualizar_grafo_com_estado_roy(self, estado, destacar_node=None):
        """Visualiza o grafo com cores baseadas no estado do algoritmo de Roy"""
        vertices_positivos = estado.get('vertices_positivos', set())
        vertices_negativos = estado.get('vertices_negativos', set())
        vertice_escolhido = estado.get('vertice_escolhido')
        vertices_processados = set()
        
        # Adiciona vértices das componentes já processadas
        for comp in estado.get('componentes', []):
            vertices_processados.update(comp)
        
        # Desenha arestas direcionais usando a função auxiliar
        todas_arestas = list(self.operacoes.grafo.get_arestas())
        
        for (v, w, peso) in todas_arestas:
            # Define cor da aresta baseada no estado
            if v in vertices_processados or w in vertices_processados:
                cor_aresta = 'lightgray'
                alpha_val = 0.3
            else:
                cor_aresta = 'darkblue'
                alpha_val = 0.8
            
            # Usa a função auxiliar para desenhar com setas
            self.desenhar_aresta_dirigida(v, w, peso, cor=cor_aresta, linewidth=2, alpha=alpha_val, zorder=2, todas_arestas=todas_arestas)
        
        # Desenha vértices com cores baseadas no estado
        for node in self.operacoes.grafo.vertices:
            x, y = self.operacoes.posicoes[node]
            
            # Determina cor do vértice
            if node in vertices_processados:
                cor = 'lightgray'
                rotulo = node
            elif node in vertices_positivos and node in vertices_negativos:
                cor = 'purple'  # Marcado com (+) e (-)
                rotulo = f'{node}\n(+)(-)'
            elif node in vertices_positivos:
                cor = 'lightgreen'  # Marcado com (+)
                rotulo = f'{node}\n(+)'
            elif node in vertices_negativos:
                cor = 'lightcoral'  # Marcado com (-)
                rotulo = f'{node}\n(-)'
            else:
                cor = 'lightblue'  # Não processado
                rotulo = node
            
            # Destaque especial para vértice escolhido
            if node == vertice_escolhido:
                tamanho = 1500
                edge_color = 'red'
                edge_width = 3
            elif node == destacar_node:
                tamanho = 1200
                edge_color = 'orange'
                edge_width = 3
            else:
                tamanho = 1000
                edge_color = 'darkred'
                edge_width = 2
            
            plt.scatter(x, y, s=tamanho, c=cor, edgecolors=edge_color, 
                       linewidths=edge_width, zorder=10)
            plt.text(x, y, rotulo, fontsize=10, fontweight='bold', 
                    color='black', ha='center', va='center', zorder=11)
        
        # Título
        fase_desc = {
            'inicializacao': 'Inicializando',
            'escolha': 'Vértice Escolhido',
            'propaga_pos': 'Propagando (+)',
            'propaga_neg': 'Propagando (-)',
            'finaliza': 'Finalizando Componente'
        }
        
        fase_atual = estado.get('fase', 'desconhecida')
        titulo = f"Algoritmo de Roy - {fase_desc.get(fase_atual, 'Processando')}"
        if vertice_escolhido:
            titulo += f" - Vértice: {vertice_escolhido}"
        
        self.definir_titulo_padronizado(titulo)
        
        # Legenda
        legenda = [
            mpatches.Patch(color='lightblue', label='Não processado'),
            mpatches.Patch(color='lightgreen', label='Marcado (+)'),
            mpatches.Patch(color='lightcoral', label='Marcado (-)'),
            mpatches.Patch(color='purple', label='Marcado (+) e (-)'),
            mpatches.Patch(color='lightgray', label='Processado')
        ]
        plt.legend(handles=legenda, loc='upper right', bbox_to_anchor=(1, 0.85), fontsize=9)
        plt.axis('off')
        plt.xlim(-5, 5)
        plt.ylim(-4, 4)

    # Eventos de drag and drop
    def encontrar_no_clicado(self, x, y, tolerancia=0.3):
        """Encontra qual nó foi clicado baseado nas coordenadas"""
        for node, (pos_x, pos_y) in self.operacoes.posicoes.items():
            distancia = np.sqrt((x - pos_x)**2 + (y - pos_y)**2)
            if distancia <= tolerancia:
                return node
        return None

    def on_press(self, event):
        """
        EVENTO DE INÍCIO DO DRAG & DROP
        
        Captura o clique do mouse e inicia arrastar vértice:
        1. Verifica se clique foi na área do grafo
        2. Identifica se clique foi sobre algum vértice
        3. Configura variáveis para tracking do drag
        4. Calcula offset para drag preciso
        
        LÓGICA DE PRECISÃO: Offset evita "salto" do vértice para posição do mouse
        """
        # =============================================================================
        # VALIDAÇÃO: CLIQUE DEVE SER NA ÁREA DO GRAFO
        # =============================================================================
        if event.inaxes != self.ax:             # Se clique não foi na área de desenho
            return                              # Ignora o evento
        
        # =============================================================================
        # DETECÇÃO DE VÉRTICE CLICADO
        # =============================================================================
        node_clicado = self.encontrar_no_clicado(event.xdata, event.ydata)  # Busca vértice próximo ao clique
        
        if node_clicado:                        # Se encontrou vértice para arrastar
            # CONFIGURAÇÃO DO ESTADO DE DRAG
            self.node_sendo_arrastado = node_clicado                        # Define qual vértice está sendo arrastado
            pos_x, pos_y = self.operacoes.posicoes[node_clicado]            # Pega posição atual do vértice
            self.offset_x = event.xdata - pos_x                             # Calcula offset X (evita salto visual)
            self.offset_y = event.ydata - pos_y                             # Calcula offset Y (evita salto visual)  
            self.press = (event.xdata, event.ydata)                         # Armazena posição inicial do clique
            self.atualizar_visualizacao(destacar_node=node_clicado)         # Destaca vértice sendo arrastado

    def on_motion(self, event):
        """
        EVENTO DURANTE O DRAG & DROP
        
        Atualiza posição do vértice enquanto é arrastado:
        1. Valida se drag está ativo e mouse está na área correta
        2. Calcula nova posição considerando offset
        3. Aplica limites para manter vértice na área visível
        4. Atualiza posição e redesenha
        
        LIMITES DE ÁREA: Impede vértice de sair da área visível do grafo
        """
        # =============================================================================
        # VALIDAÇÕES DE ESTADO DE DRAG
        # =============================================================================
        if self.node_sendo_arrastado is None or event.inaxes != self.ax:   # Se não há drag ativo ou mouse fora da área
            return                                                          # Ignora o movimento
        if self.press is None:                                              # Se não há evento de press válido
            return                                                          # Ignora o movimento
        
        # =============================================================================
        # CÁLCULO DE NOVA POSIÇÃO COM OFFSET
        # =============================================================================
        nova_x = event.xdata - self.offset_x                                # Nova posição X considerando offset
        nova_y = event.ydata - self.offset_y                                # Nova posição Y considerando offset
        
        # =============================================================================  
        # APLICAÇÃO DE LIMITES (MANTER VÉRTICE NA ÁREA VISÍVEL)
        # =============================================================================
        nova_x = max(-5, min(5, nova_x))                                    # Limita X entre -5 e +5
        nova_y = max(-4, min(4, nova_y))                                    # Limita Y entre -4 e +4
        
        # =============================================================================
        # ATUALIZAÇÃO E REDESENHO
        # =============================================================================
        self.operacoes.posicoes[self.node_sendo_arrastado] = (nova_x, nova_y)  # Atualiza posição armazenada
        self.atualizar_visualizacao(destacar_node=self.node_sendo_arrastado)   # Redesenha com nova posição

    def on_release(self, event):
        """
        EVENTO DE FIM DO DRAG & DROP
        
        Finaliza o processo de arrastar vértice:
        1. Limpa variáveis de estado do drag
        2. Remove destaque visual do vértice
        3. Salva estado para preservação entre alternâncias
        
        IMPORTANTE: Salva estado automaticamente para não perder posições
        """
        # =============================================================================
        # LIMPEZA DO ESTADO DE DRAG
        # =============================================================================
        self.node_sendo_arrastado = None       # Remove vértice sendo arrastado
        self.press = None                      # Remove dados do clique inicial
        
        # =============================================================================
        # FINALIZAÇÃO VISUAL E PERSISTÊNCIA  
        # =============================================================================
        self.atualizar_visualizacao()          # Redesenha sem destaque
        self.salvar_estado_atual()             # Salva posições para preservar entre alternâncias de tipo

    # Métodos de salvamento e carregamento de estado
    def salvar_estado_atual(self):
        """Salva o estado atual do grafo no armazenamento apropriado"""
        if self.operacoes.grafo.dirigido:
            self.estado_dirigido = {
                'vertices': self.operacoes.grafo.vertices.copy(),
                'arestas': self.operacoes.grafo.arestas.copy(),
                'adjacencia': {v: adj.copy() for v, adj in self.operacoes.grafo.adjacencia.items()},
                'posicoes': self.operacoes.posicoes.copy(),
                'contador_arestas': self.operacoes.contador_arestas
            }
        else:
            self.estado_nao_dirigido = {
                'vertices': self.operacoes.grafo.vertices.copy(),
                'arestas': self.operacoes.grafo.arestas.copy(),
                'adjacencia': {v: adj.copy() for v, adj in self.operacoes.grafo.adjacencia.items()},
                'posicoes': self.operacoes.posicoes.copy(),
                'contador_arestas': self.operacoes.contador_arestas
            }

    def carregar_estado_salvo(self):
        """Carrega o estado salvo do tipo de grafo atual"""
        if self.operacoes.grafo.dirigido:
            estado = self.estado_dirigido
        else:
            estado = self.estado_nao_dirigido
        
        # Carrega o estado se não estiver vazio
        if estado['vertices']:
            self.operacoes.grafo.vertices = estado['vertices'].copy()
            self.operacoes.grafo.arestas = estado['arestas'].copy()
            self.operacoes.grafo.adjacencia = {v: adj.copy() for v, adj in estado['adjacencia'].items()}
            self.operacoes.posicoes = estado['posicoes'].copy()
            # Restaura o contador de arestas
            self.operacoes.contador_arestas = estado.get('contador_arestas', 1)

    # Métodos de manipulação do grafo - Baseados nos arquivos de referência
    def adicionar_vertice(self, event):
        """
        INTERFACE PARA ADIÇÃO DE VÉRTICES
        
        Permite ao usuário adicionar novos vértices ao grafo através de dialog:
        1. Solicita nome personalizado para o vértice
        2. Valida se o nome já existe (evita duplicatas)
        3. Posiciona automaticamente o novo vértice
        4. Atualiza visualização e salva estado
        
        FLUXO DE VALIDAÇÃO:
        - Verifica se nome é válido e único
        - Evita nomes vazios ou duplicados
        - Fornece feedback visual e mensagens de erro
        """
        # =============================================================================
        # SETUP DO DIALOG DE ENTRADA
        # =============================================================================
        root = tk.Tk()                      # Cria janela temporária para dialog
        root.withdraw()                     # Esconde janela (apenas dialog visível)
        
        try:
            # =============================================================================
            # SOLICITAÇÃO DO NOME DO VÉRTICE
            # =============================================================================
            nome_vertice = simpledialog.askstring(
                "Adicionar Vértice",                               # Título do dialog
                "Digite o nome do novo vértice:",                  # Prompt ao usuário  
                parent=root                                        # Janela pai (para posicionamento)
            )
            
            # =============================================================================
            # VALIDAÇÃO E PROCESSAMENTO
            # =============================================================================
            if nome_vertice:                                       # Se usuário não cancelou
                nome_vertice = nome_vertice.strip()                # Remove espaços extras
                if nome_vertice in self.operacoes.grafo.vertices:  # Verifica se já existe
                    messagebox.showerror("Erro", f"Vértice '{nome_vertice}' já existe!", parent=root)
                else:
                    # ADIÇÃO SUCCESSFUL DO VÉRTICE
                    self.operacoes.inserir_vertice(nome_vertice)   # Insere no grafo
                    # Posicionamento aleatório em área visível
                    x = random.uniform(-3, 3)                      # Coordenada X aleatória
                    y = random.uniform(-2, 2)                      # Coordenada Y aleatória  
                    self.operacoes.posicoes[nome_vertice] = (x, y) # Define posição visual
                    self.atualizar_visualizacao()                  # Redesenha grafo
                    self.salvar_estado_atual()                     # Preserva mudanças para alternância de tipo
                    messagebox.showinfo("Sucesso", f"Vértice '{nome_vertice}' adicionado!", parent=root)
        except Exception as e:
            # =============================================================================
            # TRATAMENTO DE ERROS
            # =============================================================================
            messagebox.showerror("Erro", f"Erro ao adicionar vértice: {e}", parent=root)
        
        # =============================================================================
        # LIMPEZA DE RECURSOS
        # =============================================================================
        root.destroy()                      # Remove janela temporária

    def adicionar_aresta(self, event):
        """Dialog sequencial para adicionar aresta em 3 etapas"""
        root = tk.Tk()
        root.withdraw()
        
        vertices = list(self.operacoes.grafo.vertices)
        if len(vertices) < 2:
            messagebox.showwarning("Aviso", "É necessário pelo menos 2 vértices para criar uma aresta!", parent=root)
            root.destroy()
            return
        
        try:
            # Texto adaptativo baseado no tipo de grafo
            tipo_aresta = "arco" if self.operacoes.grafo.dirigido else "aresta"
            
            # Etapa 1: Vértice de origem
            vertices_str = ", ".join(vertices)
            vertice_origem = simpledialog.askstring(
                f"Adicionar {tipo_aresta.title()} - Origem",
                f"Vértices disponíveis: {vertices_str}\n\n"
                f"Digite o vértice de origem:",
                parent=root
            )
            
            if not vertice_origem or vertice_origem not in vertices:
                root.destroy()
                return
            
            # Etapa 2: Vértice de destino
            vertice_destino = simpledialog.askstring(
                f"Adicionar {tipo_aresta.title()} - Destino",
                f"Origem selecionada: {vertice_origem}\n\n"
                f"Digite o vértice de destino:",
                parent=root
            )
            
            if not vertice_destino or vertice_destino not in vertices:
                root.destroy()
                return
            
            if vertice_origem == vertice_destino:
                messagebox.showerror("Erro", "Origem e destino não podem ser iguais!", parent=root)
                root.destroy()
                return
            
            # Etapa 3: Peso da aresta
            peso_str = simpledialog.askstring(
                f"Adicionar {tipo_aresta.title()} - Peso",
                f"Origem: {vertice_origem} → Destino: {vertice_destino}\n\n"
                f"Digite o peso do {tipo_aresta}:",
                initialvalue="1",
                parent=root
            )
            
            if peso_str is None:
                root.destroy()
                return
            
            peso = int(peso_str)
            
            # Adiciona a aresta
            sucesso = self.operacoes.inserir_aresta(vertice_origem, vertice_destino, peso)
            
            if sucesso:
                self.atualizar_visualizacao()
                # Salva o estado após adicionar aresta
                self.salvar_estado_atual()
                messagebox.showinfo("Sucesso", f"{tipo_aresta.title()} {vertice_origem} → {vertice_destino} (peso {peso}) adicionada!", parent=root)
            else:
                messagebox.showerror("Erro", f"{tipo_aresta.title()} já existe!", parent=root)
                
        except ValueError:
            messagebox.showerror("Erro", "Peso deve ser um número inteiro!", parent=root)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao adicionar {tipo_aresta}: {e}", parent=root)
        
        root.destroy()

    def mostrar_info(self, event):
        """Mostra informações do grafo"""
        root = tk.Tk()
        root.withdraw()
        
        tipo_grafo = "Dirigido" if self.operacoes.grafo.dirigido else "Não Dirigido"
        tipo_aresta = "Arcos" if self.operacoes.grafo.dirigido else "Arestas"
        
        info = f"""INFORMAÇÕES DO GRAFO {tipo_grafo.upper()}:

Vértices: {len(self.operacoes.grafo.vertices)}
{tipo_aresta}: {len(self.operacoes.grafo.arestas)}

Lista de Vértices:
{', '.join(self.operacoes.grafo.vertices) if self.operacoes.grafo.vertices else 'Nenhum vértice'}

Lista de {tipo_aresta}:
"""
        
        if self.operacoes.grafo.arestas:
            for id_aresta, (origem, destino, peso) in self.operacoes.grafo.arestas.items():
                if self.operacoes.grafo.dirigido:
                    info += f"• {origem} → {destino} (peso: {peso})\n"
                else:
                    info += f"• {origem} ↔ {destino} (peso: {peso})\n"
        else:
            info += f"Nenhum {tipo_aresta.lower()}"
            
        if self.tipo_algoritmo:
            info += f"\n\nAlgoritmo Ativo: {self.tipo_algoritmo.upper()}"
            info += f"\nPasso Atual: {self.passo_atual + 1}/{self.total_passos}"

        messagebox.showinfo("Informações do Grafo", info, parent=root)
        root.destroy()

    def remover_vertice(self, event):
        """Dialog popup para remover vértice"""
        root = tk.Tk()
        root.withdraw()
        
        vertices = list(self.operacoes.grafo.vertices)
        if len(vertices) == 0:
            messagebox.showwarning("Aviso", "Não há vértices para remover!", parent=root)
            root.destroy()
            return
        
        try:
            vertices_str = ", ".join(vertices)
            vertice = simpledialog.askstring(
                "Remover Vértice",
                f"Vértices disponíveis: {vertices_str}\n\n"
                f"Digite o vértice a ser removido:",
                parent=root
            )
            
            if vertice and vertice in vertices:
                # Confirmação
                if messagebox.askyesno("Confirmar", f"Remover vértice '{vertice}'?\n\nIsto também removerá todas as arestas conectadas a ele.", parent=root):
                    self.operacoes.remover_vertice(vertice)
                    self.atualizar_visualizacao()
                    # Salva o estado após remover vértice
                    self.salvar_estado_atual()
                    messagebox.showinfo("Sucesso", f"Vértice '{vertice}' removido!", parent=root)
            elif vertice:
                messagebox.showerror("Erro", f"Vértice '{vertice}' não existe!", parent=root)
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao remover vértice: {e}", parent=root)
        
        root.destroy()

    def remover_aresta(self, event):
        """Dialog popup para remover aresta"""
        root = tk.Tk()
        root.withdraw()
        
        arestas = list(self.operacoes.grafo.arestas.keys())
        if len(arestas) == 0:
            tipo_aresta = "arcos" if self.operacoes.grafo.dirigido else "arestas"
            messagebox.showwarning("Aviso", f"Não há {tipo_aresta} para remover!", parent=root)
            root.destroy()
            return
        
        try:
            # Mostra arestas disponíveis
            tipo_aresta = "arco" if self.operacoes.grafo.dirigido else "aresta"
            arestas_info = []
            for id_aresta, (origem, destino, peso) in self.operacoes.grafo.arestas.items():
                if self.operacoes.grafo.dirigido:
                    arestas_info.append(f"{id_aresta}: {origem} → {destino} (peso: {peso})")
                else:
                    arestas_info.append(f"{id_aresta}: {origem} ↔ {destino} (peso: {peso})")
            
            arestas_str = "\n".join(arestas_info)
            
            id_aresta = simpledialog.askstring(
                f"Remover {tipo_aresta.title()}",
                f"{tipo_aresta.title()}s disponíveis:\n{arestas_str}\n\n"
                f"Digite o ID do {tipo_aresta} a ser removido:",
                parent=root
            )
            
            if id_aresta and id_aresta in arestas:
                origem, destino, peso = self.operacoes.grafo.arestas[id_aresta]
                if messagebox.askyesno("Confirmar", f"Remover {tipo_aresta} '{id_aresta}' ({origem} → {destino})?", parent=root):
                    self.operacoes.remover_aresta(id_aresta)
                    self.atualizar_visualizacao()
                    # Salva o estado após remover aresta
                    self.salvar_estado_atual()
                    messagebox.showinfo("Sucesso", f"{tipo_aresta.title()} '{id_aresta}' removida!", parent=root)
            elif id_aresta:
                messagebox.showerror("Erro", f"{tipo_aresta.title()} '{id_aresta}' não existe!", parent=root)
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao remover {tipo_aresta}: {e}", parent=root)
        
        root.destroy()

    def limpar_grafo(self, event):
        """Limpa todo o grafo"""
        root = tk.Tk()
        root.withdraw()
        
        if len(self.operacoes.grafo.vertices) == 0:
            messagebox.showinfo("Aviso", "O grafo já está vazio!", parent=root)
        else:
            if messagebox.askyesno("Confirmar", "Deseja realmente limpar todo o grafo?", parent=root):
                self.operacoes.grafo.vertices = set()
                self.operacoes.grafo.arestas = {}
                self.operacoes.grafo.adjacencia = {}
                self.operacoes.posicoes = {}
                self.resetar_tudo()
                self.atualizar_visualizacao()
                # Salva o estado após limpar grafo
                self.salvar_estado_atual()
                messagebox.showinfo("Sucesso", "Grafo limpo com sucesso!", parent=root)
        
        root.destroy()


def main():
    sistema = SistemaUnificadoGrafos()      # Cria sistema com interface adaptativa e algoritmos
    sistema.mostrar()                       # Configura interface, cria grafo exemplo e exibe tudo


if __name__ == "__main__":
    main()                                  # Chama função principal do programa
