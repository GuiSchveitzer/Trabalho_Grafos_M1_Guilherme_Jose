import tkinter as tk
from tkinter import messagebox, simpledialog
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.widgets import Button
import numpy as np
import random

from operacoes_grafo import OperacoesGrafo
from algoritmo_prim import AlgoritmoPrim
from algoritmo_bfs import AlgoritmoBFS
from algoritmo_dfs import AlgoritmoDFS
from algoritmo_roy import AlgoritmoRoy

class SistemaUnificadoGrafos:
    
    # Constantes de visualização
    FONTE_VERTICE = 12
    FONTE_TITULO = 14
    TAMANHO_NORMAL = 1000
    TAMANHO_DESTACADO = 1200
    LARGURA_BORDA_NORMAL = 2
    LARGURA_BORDA_DESTACADA = 3
    
    def __init__(self):
        '''Inicializa o sistema com todas as estruturas necessárias.'''
        
        self.operacoes = OperacoesGrafo(dirigido=False)
        
        # Controle de algoritmos tradicionais (PRIM, BFS, DFS)
        self.algoritmo_ativo = None
        self.tipo_algoritmo = None
        self.passo_atual = -1
        self.historico_passos = []
        self.total_passos = 0
        
        # Controle de drag & drop
        self.node_sendo_arrastado = None
        self.offset_x = 0
        self.offset_y = 0
        self.press = None
        
        # Controle específico do algoritmo de Roy
        self.algoritmo_roy_ativo = None
        self.passo_a_passo_ativo = False
        self.mensagem_passo = ""
        self.algoritmo_atual = None
        self.vertice_inicial_roy = None
        
        # Interface gráfica
        self.fig = None
        self.ax = None
        self.botoes = {}
        self.ax_botoes = {}
        
        # Sistema de preservação de estado
        self.estado_nao_dirigido = {
            'vertices': set(),
            'arestas': {},
            'adjacencia': {},
            'posicoes': {},
            'contador_arestas': 1,
            'inicializado': False
        }
        self.estado_dirigido = {
            'vertices': set(),
            'arestas': {},
            'adjacencia': {},
            'posicoes': {},
            'contador_arestas': 1,
            'inicializado': False
        }
        
        # Configuração Tkinter para dialogs
        self.root = tk.Tk()
        self.root.withdraw()
        
        self.criar_grafo_exemplo()
        self.salvar_estado_atual()

    def criar_grafo_exemplo(self):
        '''Cria grafos exemplo adequados para cada tipo.'''
        
        if self.operacoes.grafo.dirigido:
            vertices = ['0', '1', '2', '3', '4', '5']
            for v in vertices:
                self.operacoes.inserir_vertice(v)
            
            self.operacoes.posicoes = {
                '0': (-4, 0),   
                '2': (-1, 2),   
                '1': (2, 2),    
                '4': (0, 0),    
                '3': (-1, -2),  
                '5': (2, -2)    
            }
            
            arestas = [
                ('0', '2', 1),
                ('0', '4', 1),
                ('0', '3', 1),
                ('1', '2', 1),
                ('1', '4', 1),
                ('2', '4', 1),
                ('3', '4', 1),
                ('3', '5', 1),
                ('4', '5', 1),
                ('5', '1', 1)
            ]
            
        else:
            vertices = ["Central", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
            for v in vertices:
                self.operacoes.inserir_vertice(v)

            self.operacoes.posicoes = {
                "Central": (0, 0),     
                "A": (-3, 3),          
                "B": (-1, 3),          
                "C": (1, 1),           
                "D": (3, 1),           
                "E": (3, -1),          
                "F": (1, -3),          
                "G": (-1, -1),         
                "H": (-3, -1),         
                "I": (-1, 1),          
                "J": (-3, 1)           
            }

            arestas = [
                ("Central", "I", 5), ("Central", "G", 2), ("Central", "C", 11), ("Central", "F", 5),
                ("A", "B", 3), ("A", "J", 9), ("B", "I", 9), ("B", "C", 16),
                ("C", "I", 19), ("C", "F", 20), ("C", "E", 3), ("C", "D", 11),
                ("D", "E", 3), ("E", "F", 14), ("F", "G", 12), ("G", "H", 10),
                ("G", "I", 6), ("H", "I", 8), ("H", "J", 3), ("I", "J", 6)
            ]
        
        for origem, destino, peso in arestas:
            self.operacoes.inserir_aresta(origem, destino, peso)

    def setup_interface(self):
        '''Configura a interface gráfica principal.'''
        self.fig, self.ax = plt.subplots(figsize=(16, 10))
        plt.subplots_adjust(bottom=0.20, left=0.05, right=0.95, top=0.9)
        
        # Conecta eventos de drag and drop
        self.fig.canvas.mpl_connect('button_press_event', self.on_press)
        self.fig.canvas.mpl_connect('motion_notify_event', self.on_motion)
        self.fig.canvas.mpl_connect('button_release_event', self.on_release)
        
        self.criar_controles()
        self.atualizar_visualizacao()
        
    def mostrar(self):
        self.setup_interface()          # Configura a interface gráfica
        self.criar_grafo_exemplo()      # Cria grafo exemplo
        self.criar_controles()          # Cria os controles na interface
        self.atualizar_visualizacao()   # Mostra o grafo criado na tela
        
        plt.show()                      # Abre a janela matplotlib para interação do usuário
        if hasattr(self, 'root'):
            try:
                self.root.destroy()
            except:
                pass

    def criar_controles(self):
        
        self.criar_botoes_algoritmos()  # Cria botões específicos para o tipo atual (dirigido/não-dirigido)
        # Posicionado no canto superior direito para fácil acesso
        ax_tipo = plt.axes([0.75, 0.06, 0.12, 0.05])                       # Define área do botão
        tipo_texto = "→ Dirigido" if not self.operacoes.grafo.dirigido else "→ Não Dirigido"  # Texto dinâmico
        self.btn_tipo = Button(ax_tipo, tipo_texto)                         # Cria botão com texto apropriado
        self.btn_tipo.on_clicked(self.alternar_tipo_grafo)                  # Conecta ação de alternância

        # Layout horizontal com botões de manipulação básica do grafo
        ax_add_vertice = plt.axes([0.02, 0.12, 0.09, 0.05])
        ax_add_aresta = plt.axes([0.12, 0.12, 0.09, 0.05])
        ax_rem_vertice = plt.axes([0.22, 0.12, 0.09, 0.05])
        ax_rem_aresta = plt.axes([0.32, 0.12, 0.09, 0.05])
        ax_limpar = plt.axes([0.42, 0.12, 0.07, 0.05])
        ax_info = plt.axes([0.50, 0.12, 0.07, 0.05])
        
        # Criação dos objetos Button do matplotlib
        self.btn_add_vertice = Button(ax_add_vertice, 'Add Vértice')
        self.btn_add_aresta = Button(ax_add_aresta, 'Add Aresta')
        self.btn_rem_vertice = Button(ax_rem_vertice, 'Rem Vértice')
        self.btn_rem_aresta = Button(ax_rem_aresta, 'Rem Aresta')
        self.btn_limpar = Button(ax_limpar, 'Limpar')
        self.btn_info = Button(ax_info, 'Info')

        # Conecta cada botão à sua respectiva função de callback
        self.btn_add_vertice.on_clicked(self.adicionar_vertice)
        self.btn_add_aresta.on_clicked(self.adicionar_aresta)
        self.btn_rem_vertice.on_clicked(self.remover_vertice)
        self.btn_rem_aresta.on_clicked(self.remover_aresta)
        self.btn_limpar.on_clicked(self.limpar_grafo)
        self.btn_info.on_clicked(self.mostrar_info)

        # Estes controles permitem navegação detalhada durante execução de algoritmos
        ax_resetar = plt.axes([0.02, 0.06, 0.08, 0.05])
        ax_anterior = plt.axes([0.11, 0.06, 0.08, 0.05])
        ax_proximo = plt.axes([0.20, 0.06, 0.08, 0.05])
        ax_final = plt.axes([0.29, 0.06, 0.08, 0.05])
        
        # Criação dos botões com labels intuitivos
        self.btn_resetar = Button(ax_resetar, 'Resetar')
        self.btn_anterior = Button(ax_anterior, '← Anterior')
        self.btn_proximo = Button(ax_proximo, 'Próximo →')
        self.btn_final = Button(ax_final, 'Final')

        # Conecta os eventos de clique aos métodos correspondentes
        self.btn_resetar.on_clicked(self.resetar_algoritmo)
        self.btn_anterior.on_clicked(self.passo_anterior)
        self.btn_proximo.on_clicked(self.proximo_passo)
        self.btn_final.on_clicked(self.ir_para_final)

    def criar_botoes_algoritmos(self):
        
        # LIMPEZA DE BOTÕES ANTIGOS: Essencial para alternância de tipos
        botoes_para_remover = ['btn_prim', 'btn_bfs', 'btn_dfs', 'btn_roy_passo']
        
        # Remove todos os botões de algoritmos existentes para evitar sobreposição
        for nome_botao in botoes_para_remover:
            if hasattr(self, nome_botao): # Verifica se o botão existe
                try:
                    botao = getattr(self, nome_botao) # Obtém o botão dinamicamente
                    if hasattr(botao, 'ax') and botao.ax:
                        botao.ax.remove()
                    delattr(self, nome_botao)
                except:
                    pass

        # Força atualização visual para limpar botões antigos
        self.fig.canvas.draw()
        
        if self.operacoes.grafo.dirigido:
            # INTERFACE PARA GRAFO DIRIGIDO
            ax_bfs = plt.axes([0.75, 0.12, 0.08, 0.05])
            ax_dfs = plt.axes([0.84, 0.12, 0.08, 0.05])
            ax_roy_passo = plt.axes([0.93, 0.12, 0.06, 0.05])
            
            # CRIAÇÃO DOS BOTÕES
            self.btn_bfs = Button(ax_bfs, 'BFS')
            self.btn_dfs = Button(ax_dfs, 'DFS')
            self.btn_roy_passo = Button(ax_roy_passo, 'Roy')
            
            # Lambda permite passar parâmetro específico ('bfs'/'dfs') ao callback do botão
            self.btn_bfs.on_clicked(lambda event: self.carregar_algoritmo('bfs'))
            self.btn_dfs.on_clicked(lambda event: self.carregar_algoritmo('dfs'))
            # Roy não precisa de lambda - assinatura já é compatível com callback (aceita event)
            self.btn_roy_passo.on_clicked(self.iniciar_roy_passo_a_passo)
                
        else:
            # INTERFACE PARA GRAFO NÂO DIRIGIDO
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
        dirigido_novo = not self.operacoes.grafo.dirigido  # Inverte o tipo atual
        
        self.salvar_estado_atual()
        
        # Cria completamente novo sistema de operações com o novo tipo
        self.operacoes = OperacoesGrafo(dirigido=dirigido_novo)
        
        # Verifica se já existe um grafo salvo para o novo tipo
        estado_novo = self.estado_dirigido if dirigido_novo else self.estado_nao_dirigido
        
        # Verifica se o estado tem vértices (não vazio)
        if estado_novo and estado_novo.get('vertices') and len(estado_novo['vertices']) > 0:
            self.carregar_estado_salvo()
        elif not estado_novo.get('inicializado', False):
            # Só cria exemplo se nunca foi inicializado (primeira vez)
            self.criar_grafo_exemplo()
            self.salvar_estado_atual()  # Salva o exemplo para futuras alternâncias
        
        self.resetar_tudo()
        
        # Atualiza o texto do botão para refletir a próxima ação possível
        tipo_texto = "→ Dirigido" if not dirigido_novo else "→ Não Dirigido"
        self.btn_tipo.label.set_text(tipo_texto)
        
        # Recria todos os botões de algoritmos para o novo tipo
        self.criar_botoes_algoritmos()
        
        self.atualizar_visualizacao()
    
    def mostrar_sucesso(self, mensagem, parent=None):
        '''Mostra mensagem de sucesso padronizada.'''
        if parent is None:
            parent = self.criar_janela_dialog()
        messagebox.showinfo("Sucesso", mensagem, parent=parent)
        if parent != self.root:
            parent.destroy()
    
    def mostrar_erro(self, mensagem, parent=None):
        '''Mostra mensagem de erro padronizada.'''
        if parent is None:
            parent = self.criar_janela_dialog()
        messagebox.showerror("Erro", mensagem, parent=parent)
        if parent != self.root:
            parent.destroy()
    
    def mostrar_aviso(self, mensagem, parent=None):
        '''Mostra mensagem de aviso padronizada.'''
        if parent is None:
            parent = self.criar_janela_dialog()
        messagebox.showwarning("Aviso", mensagem, parent=parent)
        if parent != self.root:
            parent.destroy()
    
    def confirmar_acao(self, mensagem, titulo="Confirmar", parent=None):
        '''Solicita confirmação do usuário.'''
        if parent is None:
            parent = self.criar_janela_dialog()
        resultado = messagebox.askyesno(titulo, mensagem, parent=parent)
        if parent != self.root:
            parent.destroy()
        return resultado
    
    def criar_janela_dialog(self):
        '''Cria janela temporária para dialogs.'''
        root = tk.Tk()
        root.withdraw()
        return root
    
    def solicitar_texto(self, titulo, prompt, valor_inicial="", parent=None):
        '''Solicita entrada de texto do usuário.'''
        if parent is None:
            parent = self.criar_janela_dialog()
        resultado = simpledialog.askstring(titulo, prompt, initialvalue=valor_inicial, parent=parent)
        if parent != self.root:
            parent.destroy()
        return resultado

    def resetar_tudo(self):
        '''Reset completo'''
        self.algoritmo_ativo = None         
        self.tipo_algoritmo = None
        self.passo_atual = -1
        self.historico_passos = []
        self.total_passos = 0
        
        # ROY específico
        if self.algoritmo_roy_ativo:
            self.algoritmo_roy_ativo.resetar_algoritmo()
        self.algoritmo_roy_ativo = None
        self.passo_a_passo_ativo = False
        self.mensagem_passo = ""
        self.algoritmo_atual = None
        self.vertice_inicial_roy = None

    def carregar_algoritmo(self, tipo):
        try:
            self.resetar_tudo()
        
            # Cada algoritmo tem requisitos específicos de tipo de grafo
            if tipo == 'prim' and not self.operacoes.grafo.dirigido:
                self.carregar_prim()
            elif tipo == 'bfs':
                self.carregar_bfs()
            elif tipo == 'dfs':
                self.carregar_dfs()

            self.atualizar_visualizacao()
            
        except Exception as e:
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("Erro", f"Erro ao carregar algoritmo: {e}", parent=root)
            root.destroy()

    def carregar_prim(self):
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
        historico = self.algoritmo_ativo.executar_prim(vertice_inicial, modo_silencioso=True)
        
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
        '''Carrega o algoritmo BFS'''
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
        
        self.algoritmo_ativo = AlgoritmoBFS(self.operacoes) # Instancia BFS
        self.tipo_algoritmo = 'bfs'
        
        # Executa BFS e converte para formato de passos
        arvore_bfs, ordem_visitacao = self.algoritmo_ativo.executar_bfs(vertice_inicial, modo_silencioso=True)
        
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
        '''Carrega o algoritmo DFS'''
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
        arvore_dfs, ordem_visitacao = self.algoritmo_ativo.executar_dfs(vertice_inicial, modo_silencioso=True)
        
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
        '''Reset da interface - usado quando usuário clica no botão Resetar'''
        self.resetar_tudo()
        self.atualizar_visualizacao()  # Atualiza a tela

    def passo_anterior(self, event):
        if self.passo_atual > 0:
            self.passo_atual -= 1
            self.atualizar_visualizacao()

    def proximo_passo(self, event):
        if self.algoritmo_atual == 'roy' and self.historico_passos:    # Se ROY estiver ativo com histórico
            if self.passo_atual < len(self.historico_passos) - 1: 
                self.passo_atual += 1
                self.atualizar_visualizacao()                          
       
        elif self.passo_atual < self.total_passos - 1:
            self.passo_atual += 1                                      
            self.atualizar_visualizacao()                              

    def ir_para_final(self, event):
        if self.historico_passos:
            self.passo_atual = self.total_passos - 1
            self.atualizar_visualizacao()

    def iniciar_roy_passo_a_passo(self, event):
        '''Inicia o algoritmo de Roy em modo passo a passo'''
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
            
            if vertice_inicial is None:
                return
            
            if vertice_inicial.strip() == "":
                vertice_inicial = None  # Escolha automática
            else:
                vertice_inicial = vertice_inicial.strip()  # Limpa espaços extras
                if vertice_inicial not in vertices_disponiveis:
                    root = tk.Tk()
                    root.withdraw()
                    messagebox.showerror("Erro", f"Vértice '{vertice_inicial}' não existe!", parent=root)
                    root.destroy()
                    return
            
            # Cria instância do algoritmo e gera todos os passos
            self.algoritmo_roy_ativo = AlgoritmoRoy(self.operacoes)
            self.vertice_inicial_roy = vertice_inicial
            if vertice_inicial:
                self.algoritmo_roy_ativo.definir_vertice_inicial(vertice_inicial)
            
            self.historico_passos = []
            self.passo_atual = 0
            self.algoritmo_atual = 'roy'
            self.passo_a_passo_ativo = True
            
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
        '''Visualiza o estado inicial do algoritmo'''
        if self.operacoes.grafo.dirigido:
            self.visualizar_grafo_dirigido_inicial(destacar_node)
        else:
            self.visualizar_grafo_nao_dirigido_inicial(destacar_node)
    
    def visualizar_estado_final(self, destacar_node=None):
        '''Visualiza o estado final do algoritmo'''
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
        plt.title(titulo, fontsize=self.FONTE_TITULO, fontweight='bold', pad=20)

    def configurar_plot_padrao(self):
        plt.axis('off')
        plt.xlim(-5, 5)
        plt.ylim(-4, 4)

    def mostrar_erro(self, mensagem):
        root = tk._default_root or tk.Tk()
        root.withdraw()
        messagebox.showerror("Erro", mensagem, parent=root)

    def desenhar_vertice_padrao(self, node, destacar_node=None, cor_personalizada=None, edge_color_personalizada=None):
        x, y = self.operacoes.posicoes[node]
        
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
        '''Valida se um vértice existe no grafo'''
        return vertice in self.operacoes.grafo.vertices

    def desenhar_todos_vertices(self, destacar_node=None, cor_personalizada=None, edge_color_personalizada=None):
        '''Função auxiliar para desenhar todos os vértices do grafo'''
        for node in self.operacoes.grafo.vertices:
            self.desenhar_vertice_padrao(node, destacar_node, cor_personalizada, edge_color_personalizada)

    def atualizar_visualizacao(self, destacar_node=None):
        self.ax.clear()                     # Remove todos os elementos visuais anteriores
        plt.sca(self.ax)                    # Define eixo atual para desenho subsequente
        
        if self.algoritmo_atual == 'roy' and self.historico_passos:
            self.visualizar_roy(destacar_node)

        elif self.tipo_algoritmo and self.passo_atual >= 0 and self.historico_passos:
            # ALGORITMO ATIVO COM NAVEGAÇÃO TRADICIONAL
            if self.passo_atual < len(self.historico_passos) - 1:
                passo = self.historico_passos[self.passo_atual]         # Pega dados do passo atual
                self.visualizar_passo_tradicional(passo, destacar_node) # Visualiza com cores específicas
            elif self.passo_atual < len(self.historico_passos):
                self.visualizar_estado_final(destacar_node)
            else:
                self.visualizar_estado_final(destacar_node)
                
        elif self.tipo_algoritmo and self.passo_atual == -1:
            # ALGORITMO CARREGADO MAS NO ESTADO INICIAL
            self.visualizar_estado_inicial(destacar_node)
        else:
            # NENHUM ALGORITMO ATIVO apenas o grafo base sem algoritmos
            self.visualizar_grafo_inicial(destacar_node)

        self.fig.canvas.draw()              # Atualiza a tela com as mudanças visuais

    def desenhar_aresta_dirigida(self, v, w, peso, cor='darkblue', linewidth=2, alpha=0.8, zorder=2, todas_arestas=None, mostrar_peso=True):
        '''Desenha uma aresta dirigida com setas, considerando arestas bidirecionais'''
        x0, y0 = self.operacoes.posicoes[v]
        x1, y1 = self.operacoes.posicoes[w]
        
        # OTIMIZAÇÃO: Se a lista de arestas não foi fornecida como parâmetro,
        # busca todas as arestas do grafo (necessário para detectar arestas bidirecionais)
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
        # Desenho das arestas: Primeira camada visual (zorder=2)
        for (v, w, peso) in self.operacoes.grafo.get_arestas():
            x0, y0 = self.operacoes.posicoes[v]  # Posição do vértice origem
            x1, y1 = self.operacoes.posicoes[w]  # Posição do vértice destino
            
            # Linha da aresta: azul com transparência para suavidade visual
            plt.plot([x0, x1], [y0, y1], color='blue', linewidth=2, alpha=0.7, zorder=2)
            
            # peso da aresta: Posicionado no meio da aresta
            px, py = (x0 + x1) / 2, (y0 + y1) / 2  # Ponto médio
            plt.text(px, py, str(peso), fontsize=10, fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.2', facecolor='yellow', alpha=0.8),
                    ha='center', va='center', zorder=3)  # zorder=3 para ficar sobre arestas

        # Usando função auxiliar padronizada (zorder mais alto)
        self.desenhar_todos_vertices(destacar_node, cor_personalizada='lightblue', edge_color_personalizada='black')

        # Mostra qual algoritmo está sendo usado
        algoritmo_nome = self.tipo_algoritmo.upper() if self.tipo_algoritmo else "SISTEMA"
        plt.title(f"Estado Inicial - Algoritmo {algoritmo_nome}\nUse os botões para navegar pelos passos", 
                 fontsize=14, fontweight='bold', pad=20)
        
        # CONFIGURAÇÃO PADRÃO: Eixos, grid, limites, etc.
        self.configurar_plot_padrao()
    
    def visualizar_grafo_dirigido_inicial(self, destacar_node=None):
        if not self.operacoes.grafo.vertices:
            plt.title("Grafo Dirigido Vazio - Use os botões para adicionar vértices e arcos", 
                     fontsize=14, fontweight='bold', pad=20)
            plt.axis('off')
            plt.xlim(-5, 5)
            plt.ylim(-4, 4)
            return

        # Obtém lista completa das arestas para análise de direções bidirecionais
        todas_arestas = list(self.operacoes.grafo.get_arestas())
        
        # Para cada aresta, desenha individualmente com setas apropriadas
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
        '''Visualiza o grafo no estado inicial - sem algoritmo carregado'''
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
        '''Visualiza grafo dirigido'''
        if not self.operacoes.grafo.vertices:
            titulo_base = "Grafo Dirigido Vazio - Use os botões para adicionar vértices e arcos"
            titulo_completo = f"{titulo_extra}\n{titulo_base}" if titulo_extra else titulo_base
            plt.title(titulo_completo, fontsize=14, fontweight='bold', pad=20)
            plt.axis('off')
            plt.xlim(-5, 5)
            plt.ylim(-4, 4)
            return

        todas_arestas = list(self.operacoes.grafo.get_arestas())
        for (v, w, peso) in todas_arestas:
            self.desenhar_aresta_dirigida(v, w, peso, cor='darkblue', linewidth=2, alpha=0.8, zorder=2, todas_arestas=todas_arestas)

        # Desenha vértices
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
        '''Visualiza grafo não dirigido'''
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
        
        # Desenha vértices
        self.desenhar_todos_vertices(destacar_node, cor_personalizada='lightblue', edge_color_personalizada='darkblue')
        
        titulo_base = f"Grafo Não Dirigido - Arraste os vértices para reorganizar\n" \
                     f"Vértices: {self.operacoes.contar_vertices()}, Arestas: {self.operacoes.contar_arestas()}"
        titulo_completo = f"{titulo_extra}\n{titulo_base}" if titulo_extra else titulo_base
        plt.title(titulo_completo, fontsize=14, fontweight='bold', pad=20)
        
        plt.axis('off')
        plt.xlim(-5, 5)
        plt.ylim(-4, 4)

    def visualizar_passo_tradicional(self, passo, destacar_node=None):
        '''Visualiza passo tradicional (PRIM, BFS, DFS)'''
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
            # Para grafo dirigido, desenha arestas com setas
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
                    # Para grafo dirigido, usa setas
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
    
    def visualizar_roy(self, destacar_node=None):
        '''Visualiza o Roy'''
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
        '''Visualiza o grafo com cores baseadas no estado do algoritmo de Roy'''
        vertices_positivos = estado.get('vertices_positivos', set())
        vertices_negativos = estado.get('vertices_negativos', set())
        vertice_escolhido = estado.get('vertice_escolhido')
        vertices_processados = set()
        
        # Adiciona vértices das componentes já processadas
        for comp in estado.get('componentes', []):
            vertices_processados.update(comp)
        
        # Desenha arestas direcionais
        todas_arestas = list(self.operacoes.grafo.get_arestas())
        
        for (v, w, peso) in todas_arestas:
            # Define cor da aresta baseada no estado
            if v in vertices_processados or w in vertices_processados:
                cor_aresta = 'lightgray'
                alpha_val = 0.3
            else:
                cor_aresta = 'darkblue'
                alpha_val = 0.8
            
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
        '''Encontra qual nó foi clicado baseado nas coordenadas'''
        for node, (pos_x, pos_y) in self.operacoes.posicoes.items():
            distancia = np.sqrt((x - pos_x)**2 + (y - pos_y)**2)
            if distancia <= tolerancia:
                return node
        return None

    def on_press(self, event):
        if event.inaxes != self.ax:             # Se clique não foi na área de desenho ignora o evento
            return                              

        node_clicado = self.encontrar_no_clicado(event.xdata, event.ydata)  # Busca vértice próximo ao clique
        
        if node_clicado:                        # Se encontrou vértice para arrastar
            # CONFIGURAÇÃO DO ESTADO DE DRAG
            self.node_sendo_arrastado = node_clicado
            pos_x, pos_y = self.operacoes.posicoes[node_clicado]
            self.offset_x = event.xdata - pos_x
            self.offset_y = event.ydata - pos_y
            self.press = (event.xdata, event.ydata)                         # Armazena posição inicial do clique
            self.atualizar_visualizacao(destacar_node=node_clicado)

    def on_motion(self, event):
        if self.node_sendo_arrastado is None or event.inaxes != self.ax:
            return
        if self.press is None:
            return
        
        nova_x = event.xdata - self.offset_x                                # Nova posição X considerando offset
        nova_y = event.ydata - self.offset_y                                # Nova posição Y considerando offset
        
        nova_x = max(-5, min(5, nova_x))                                    # Limita X entre -5 e +5
        nova_y = max(-4, min(4, nova_y))                                    # Limita Y entre -4 e +4
        
        self.operacoes.posicoes[self.node_sendo_arrastado] = (nova_x, nova_y)  # Atualiza posição armazenada
        self.atualizar_visualizacao(destacar_node=self.node_sendo_arrastado)   # Redesenha com nova posição

    def on_release(self, event):
        self.node_sendo_arrastado = None
        self.press = None
        
        self.atualizar_visualizacao()          # Redesenha sem o destaque de exibição
        self.salvar_estado_atual()             # Salva posições para preservar entre alternâncias de tipo

    # Métodos de salvamento e carregamento de estado
    def salvar_estado_atual(self):
        '''Salva o estado atual do grafo no armazenamento apropriado'''
        if self.operacoes.grafo.dirigido:
            self.estado_dirigido = {
                'vertices': self.operacoes.grafo.vertices.copy(),
                'arestas': self.operacoes.grafo.arestas.copy(),
                'adjacencia': {v: adj.copy() for v, adj in self.operacoes.grafo.adjacencia.items()},
                'posicoes': self.operacoes.posicoes.copy(),
                'contador_arestas': self.operacoes.contador_arestas,
                'inicializado': True
            }
        else:
            self.estado_nao_dirigido = {
                'vertices': self.operacoes.grafo.vertices.copy(),
                'arestas': self.operacoes.grafo.arestas.copy(),
                'adjacencia': {v: adj.copy() for v, adj in self.operacoes.grafo.adjacencia.items()},
                'posicoes': self.operacoes.posicoes.copy(),
                'contador_arestas': self.operacoes.contador_arestas,
                'inicializado': True
            }

    def carregar_estado_salvo(self):
        '''Carrega o estado salvo do tipo de grafo atual'''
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

    # Métodos de manipulação do grafo
    def adicionar_vertice(self, event):
        try:
            # Solicita nome do vértice
            nome_vertice = self.solicitar_texto(
                "Adicionar Vértice",
                "Digite o nome do novo vértice:"
            )
            
            if nome_vertice is None:
                return
            
            # Chama lógica de negócio
            sucesso, mensagem = self.operacoes.adicionar_vertice_com_posicao(nome_vertice)
            
            if sucesso:
                self.atualizar_visualizacao()
                self.salvar_estado_atual()
                self.mostrar_sucesso(mensagem)
            else:
                self.mostrar_erro(mensagem)
                
        except Exception as e:
            self.mostrar_erro(f"Erro inesperado ao adicionar vértice: {e}")

    def adicionar_aresta(self, event):
        '''Interface para adição de arestas'''
        vertices = self.operacoes.obter_lista_vertices_ordenada()
        if len(vertices) < 2:
            self.mostrar_aviso("É necessário pelo menos 2 vértices para criar uma aresta!")
            return
        
        try:
            tipo_aresta = "arco" if self.operacoes.grafo.dirigido else "aresta"
            vertices_str = ", ".join(vertices)
            vertice_origem = self.solicitar_texto(
                f"Adicionar {tipo_aresta.title()} - Origem",
                f"Vértices disponíveis: {vertices_str}\n\n"
                f"Digite o vértice de origem:"
            )
            
            if not vertice_origem:
                return
            
            vertice_destino = self.solicitar_texto(
                f"Adicionar {tipo_aresta.title()} - Destino", 
                f"Origem selecionada: {vertice_origem}\n\n"
                f"Digite o vértice de destino:"
            )
            
            if not vertice_destino:
                return
            
            peso_str = self.solicitar_texto(
                f"Adicionar {tipo_aresta.title()} - Peso",
                f"Origem: {vertice_origem} → Destino: {vertice_destino}\n\n"
                f"Digite o peso do {tipo_aresta}:",
                valor_inicial="1"
            )
            
            if peso_str is None:
                return
            
            sucesso, mensagem = self.operacoes.adicionar_aresta_com_validacao(
                vertice_origem, vertice_destino, peso_str
            )
            
            if sucesso:
                self.atualizar_visualizacao()
                self.salvar_estado_atual()
                self.mostrar_sucesso(mensagem)
            else:
                self.mostrar_erro(mensagem)
                
        except Exception as e:
            self.mostrar_erro(f"Erro inesperado ao adicionar {tipo_aresta}: {e}")

    def mostrar_info(self, event):
        '''Interface para exibir informações do grafo'''
        try:
            info = self.operacoes.obter_informacoes_completas()
            
            # Adiciona informações de algoritmo se houver
            if self.tipo_algoritmo:
                info += f"\n\nAlgoritmo Ativo: {self.tipo_algoritmo.upper()}"
                info += f"\nPasso Atual: {self.passo_atual + 1}/{self.total_passos}"
            
            # Exibe informações
            parent = self.criar_janela_dialog()
            messagebox.showinfo("Informações do Grafo", info, parent=parent)
            parent.destroy()
            
        except Exception as e:
            self.mostrar_erro(f"Erro ao obter informações: {e}")

    def remover_vertice(self, event):
        '''Interface para remoção de vértices'''
        try:
            vertices = self.operacoes.obter_lista_vertices_ordenada()
            if not vertices:
                self.mostrar_aviso("Não há vértices para remover!")
                return
            
            vertices_str = ", ".join(vertices)
            vertice = self.solicitar_texto(
                "Remover Vértice",
                f"Vértices disponíveis: {vertices_str}\n\n"
                f"Digite o vértice a ser removido:"
            )
            
            if not vertice:
                return
            
            if not self.confirmar_acao(
                f"Remover vértice '{vertice}'?\n\n"
                f"Isto também removerá todas as arestas conectadas a ele.",
                "Confirmar Remoção"
            ):
                return
            
            sucesso, mensagem = self.operacoes.remover_vertice_com_validacao(vertice)
            
            if sucesso:
                self.atualizar_visualizacao()
                self.salvar_estado_atual()
                self.mostrar_sucesso(mensagem)
            else:
                self.mostrar_erro(mensagem)
                
        except Exception as e:
            self.mostrar_erro(f"Erro inesperado ao remover vértice: {e}")

    def remover_aresta(self, event):
        '''Interface para remoção de arestas'''
        try:
            arestas = self.operacoes.obter_lista_arestas_formatada()
            if not arestas:
                tipo_aresta = "arcos" if self.operacoes.grafo.dirigido else "arestas"
                self.mostrar_aviso(f"Não há {tipo_aresta} para remover!")
                return
            
            # Mostra arestas disponíveis
            tipo_aresta = "arco" if self.operacoes.grafo.dirigido else "aresta"
            arestas_str = "\n".join(arestas)
            
            id_aresta = self.solicitar_texto(
                f"Remover {tipo_aresta.title()}",
                f"{tipo_aresta.title()}s disponíveis:\n{arestas_str}\n\n"
                f"Digite o ID do {tipo_aresta} a ser removido:"
            )
            
            if not id_aresta:
                return
            
            # Faz validação se a aresta existe
            if id_aresta.strip() not in self.operacoes.grafo.arestas:
                self.mostrar_erro(f"{tipo_aresta.title()} '{id_aresta}' não existe!")
                return
            
            # Obtém informações para confirmação
            origem, destino, peso = self.operacoes.grafo.arestas[id_aresta.strip()]
            
            # Confirmação antes de remover
            if self.confirmar_acao(
                f"Remover {tipo_aresta} '{id_aresta}' ({origem} → {destino})?",
                "Confirmar Remoção"
            ):
                sucesso, mensagem, _ = self.operacoes.remover_aresta_com_validacao(id_aresta)
                
                if sucesso:
                    self.atualizar_visualizacao()
                    self.salvar_estado_atual()
                    self.mostrar_sucesso(mensagem)
                else:
                    self.mostrar_erro(mensagem)
                
        except Exception as e:
            tipo_aresta = "aresta" if not self.operacoes.grafo.dirigido else "arco"
            self.mostrar_erro(f"Erro inesperado ao remover {tipo_aresta}: {e}")

    def limpar_grafo(self, event):
        '''Interface para limpeza do grafo - APENAS UI.'''
        try:
            # Primeiro verifica se o grafo não está vazio
            if not self.operacoes.grafo.vertices and not self.operacoes.grafo.arestas:
                self.mostrar_aviso("O grafo já está vazio!")
                return
            
            # Pede confirmação antes de limpar
            if not self.confirmar_acao(
                "Deseja realmente limpar todo o grafo?\n\n"
                "Esta ação removerá todos os vértices e arestas.",
                "Confirmar Limpeza"
            ):
                return
            
            # Realiza a limpeza
            sucesso, mensagem = self.operacoes.limpar_grafo_completo()
            
            if sucesso:
                self.resetar_tudo()
                self.atualizar_visualizacao()
                self.salvar_estado_atual()  # Salva o estado limpo no backup
                self.mostrar_sucesso(mensagem)
            else:
                self.mostrar_erro(mensagem)
            
        except Exception as e:
            self.mostrar_erro(f"Erro inesperado ao limpar grafo: {e}")


def main():
    sistema = SistemaUnificadoGrafos()      
    sistema.mostrar()                       


if __name__ == "__main__":
    main()
