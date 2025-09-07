"""
Implementação do Algoritmo de Roy para encontrar Componentes Conexas em Grafos Dirigidos
Baseado no algoritmo Roy-Warshall com visualização passo a passo INTERATIVA
"""

import matplotlib.pyplot as plt  # Biblioteca para criação de gráficos e visualizações
import matplotlib.patches as mpatches  # Módulo para criação de patches (elementos gráficos) no matplotlib
import numpy as np  # Biblioteca para operações matemáticas e arrays
from operacoes_grafo import OperacoesGrafo  # Importa classe de operações do grafo

class AlgoritmoRoy:  # Classe que implementa o algoritmo de Roy para componentes fortemente conexas
    def __init__(self, operacoes_grafo):  # Método construtor da classe Roy
        self.operacoes = operacoes_grafo  # Armazena referência para as operações do grafo
        self.grafo = operacoes_grafo.grafo  # Referência direta ao grafo para facilitar acesso
        self.vertices = sorted(list(self.grafo.vertices))  # Lista ordenada de vértices do grafo
        self.n = len(self.vertices)  # Quantidade total de vértices no grafo
        self.historico_passos = []  # Lista que armazena histórico detalhado de cada passo
        
        # Controle de vértice inicial personalizado
        self.vertice_inicial_personalizado = None  # Vértice específico para iniciar o algoritmo (se desejado)
        
        # Mapeamento vértice -> índice
        self.vertice_para_indice = {v: i for i, v in enumerate(self.vertices)}  # Mapeia nome do vértice para índice numérico
        self.indice_para_vertice = {i: v for i, v in enumerate(self.vertices)}  # Mapeia índice numérico para nome do vértice
    
    def definir_vertice_inicial(self, vertice):  # Método para definir vértice inicial específico
        """Define um vértice específico para iniciar o algoritmo"""
        if vertice in self.vertices:  # Verifica se o vértice existe no grafo
            self.vertice_inicial_personalizado = vertice  # Define o vértice inicial personalizado
        else:  # Se o vértice não existe
            raise ValueError(f"Vértice '{vertice}' não existe no grafo")  # Lança erro informativo
        
    def criar_matriz_adjacencia(self):  # Método para criar matriz de adjacência do grafo
        """Cria a matriz de adjacência inicial"""
        matriz = [[0 for _ in range(self.n)] for _ in range(self.n)]  # Cria matriz n×n preenchida com zeros
        
        # Preenche com as arestas existentes
        for v in self.vertices:  # Para cada vértice do grafo
            i = self.vertice_para_indice[v]  # Obtém índice do vértice na matriz
            vizinhos = self.grafo.vizinhos(v)  # Obtém lista de vizinhos do vértice
            for w, _, _ in vizinhos:  # Para cada vizinho (w = vértice, _ = outros dados não usados aqui)
                j = self.vertice_para_indice[w]  # Obtém índice do vizinho na matriz
                matriz[i][j] = 1  # Marca conexão na matriz (1 = existe aresta)
        
        # Diagonal principal (cada vértice alcança ele mesmo)
        for i in range(self.n):  # Para cada posição da diagonal principal
            matriz[i][i] = 1  # Marca que vértice alcança a si mesmo
            
        return matriz  # Retorna matriz de adjacência completa
    
    def algoritmo_roy_passo_a_passo(self):
        """
        Implementa o Algoritmo de Roy conforme especificação:
        - Escolhe vértice v e marca com (+) e (-)
        - Marca com (+) todos os sucessores alcançáveis 
        - Marca com (-) todos os antecessores alcançáveis
        - Componente = interseção de (+) e (-)
        """
        if not self.vertices:  # Verifica se existem vértices no grafo
            return [], []  # Retorna listas vazias se não há vértices
        
        self.historico_passos = []  # Inicializa lista de histórico de passos
        
        # Inicialização
        V = set(self.vertices)  # Conjunto de vértices ainda não processados (cópia dos vértices originais)
        componentes = []  # Lista que armazenará as componentes fortemente conexas encontradas
        i = 0  # Contador de componentes encontradas
        
        self.historico_passos.append({  # Adiciona passo inicial ao histórico
            'passo': 0,  # Número do passo (inicial = 0)
            'descricao': 'Inicialização do Algoritmo de Roy',  # Descrição do que está acontecendo
            'V_atual': V.copy(),  # Cópia do conjunto atual de vértices não processados
            'componentes': [],  # Lista de componentes encontradas até agora (vazia no início)
            'vertices_positivos': set(),  # Conjunto de vértices marcados com (+) (vazio no início)
            'vertices_negativos': set()  # Conjunto de vértices marcados com (-) (vazio no início)
        })
        
        # Algoritmo principal
        while V:  # Continua enquanto existem vértices não processados
            i += 1  # Incrementa contador de iterações/componentes
            
            # Escolher um vértice v qualquer de V
            if self.vertice_inicial_personalizado and self.vertice_inicial_personalizado in V:  # Se há vértice inicial personalizado disponível
                # Usa vértice inicial personalizado se disponível
                v = self.vertice_inicial_personalizado  # Define vértice escolhido como o personalizado
                # Remove a personalização após primeira uso
                self.vertice_inicial_personalizado = None  # Limpa personalização para próximas iterações
            else:  # Se não há personalização ou vértice personalizado já foi usado
                # Escolha automática (primeiro disponível)
                v = next(iter(V))  # Escolhe arbitrariamente o primeiro vértice do conjunto V
            
            # Inicializar marcações
            vertices_positivos = set()  # Conjunto para vértices marcados com (+) nesta iteração
            vertices_negativos = set()  # Conjunto para vértices marcados com (-) nesta iteração
            
            # Marcar v com (+) e (-)
            vertices_positivos.add(v)  # Adiciona vértice escolhido ao conjunto de marcados com (+)
            vertices_negativos.add(v)  # Adiciona vértice escolhido ao conjunto de marcados com (-)
            
            self.historico_passos.append({  # Adiciona passo ao histórico
                'passo': f'{i}.1',  # Identificador do passo (iteração.sub-passo)
                'descricao': f'Escolher vértice {v} e marcar com (+) e (-)',  # Descrição do que foi feito
                'V_atual': V.copy(),  # Cópia do conjunto de vértices ainda não processados
                'componentes': componentes.copy(),  # Cópia das componentes encontradas até agora
                'vertices_positivos': vertices_positivos.copy(),  # Cópia dos vértices marcados com (+)
                'vertices_negativos': vertices_negativos.copy(),  # Cópia dos vértices marcados com (-)
                'vertice_escolhido': v  # Vértice que foi escolhido nesta iteração
            })
            
            # Enquanto for possível marcar com (+) vértices não marcados com (+)
            # que tenham como sucessor um vértice marcado com (+)
            mudou_positivo = True  # Flag para controlar se houve mudança na marcação (+)
            while mudou_positivo:  # Continua enquanto conseguir marcar novos vértices com (+)
                mudou_positivo = False  # Assume que não haverá mudança nesta iteração
                
                # Para cada vértice w em V não marcado com (+)
                for w in V:  # Percorre todos os vértices ainda não processados
                    if w not in vertices_positivos:  # Se vértice w não está marcado com (+)
                        # Verificar se w tem sucessor marcado com (+)
                        vizinhos_w = self.grafo.vizinhos(w)  # Obtém lista de vizinhos/sucessores de w
                        tem_sucessor_positivo = False  # Flag para verificar se tem sucessor marcado (+)
                        for sucessor in vizinhos_w:  # Para cada sucessor de w
                            if sucessor in vertices_positivos:  # Se sucessor está marcado com (+)
                                tem_sucessor_positivo = True  # Confirma que w tem sucessor marcado (+)
                                break  # Sai do loop, já encontrou um sucessor marcado
                        
                        # Se w tem sucessor marcado (+), marcar w com (+)
                        if tem_sucessor_positivo:  # Se encontrou sucessor marcado com (+)
                            vertices_positivos.add(w)  # Marca w com (+)
                            mudou_positivo = True  # Indica que houve mudança, precisa continuar loop
                
                if mudou_positivo:  # Se houve mudança na marcação (+)
                    self.historico_passos.append({  # Registra passo de propagação (+) no histórico
                        'passo': f'{i}.2',  # Identificador do sub-passo de propagação positiva
                        'descricao': f'Propagar (+): marcar sucessores de vértices marcados (+)',  # Descrição da propagação
                        'V_atual': V.copy(),  # Estado atual dos vértices não processados
                        'componentes': componentes.copy(),  # Componentes encontradas até agora
                        'vertices_positivos': vertices_positivos.copy(),  # Vértices marcados com (+) após propagação
                        'vertices_negativos': vertices_negativos.copy()  # Vértices marcados com (-) (inalterado neste passo)
                    })
            
            # Enquanto for possível marcar com (-) vértices não marcados com (-)
            # que tenham como antecessor um vértice marcado com (-)
            mudou_negativo = True  # Flag para controlar se houve mudança na marcação (-)
            while mudou_negativo:  # Continua enquanto conseguir marcar novos vértices com (-)
                mudou_negativo = False  # Assume que não haverá mudança nesta iteração
                
                # Para cada vértice w em V não marcado com (-)
                for w in V:  # Percorre todos os vértices ainda não processados
                    if w not in vertices_negativos:  # Se vértice w não está marcado com (-)
                        # Verificar se w tem antecessor marcado com (-)
                        # Um antecessor de w é um vértice que aponta para w
                        tem_antecessor_negativo = False  # Flag para verificar se tem antecessor marcado (-)
                        
                        # Procurar por vértices que apontam para w
                        for possivel_antecessor in vertices_negativos:  # Para cada vértice marcado com (-)
                            if possivel_antecessor in V:  # Se o possível antecessor ainda está em V
                                vizinhos_antecessor = self.grafo.vizinhos(possivel_antecessor)  # Obtém sucessores do antecessor
                                for sucessor in vizinhos_antecessor:  # Para cada sucessor do possível antecessor
                                    if sucessor == w:  # Se o sucessor é w (ou seja, antecessor aponta para w)
                                        tem_antecessor_negativo = True  # Confirma que w tem antecessor marcado (-)
                                        break  # Sai do loop, já encontrou um antecessor
                            if tem_antecessor_negativo:  # Se já encontrou antecessor
                                break  # Sai do loop externo também
                        
                        # Se w tem antecessor marcado (-), marcar w com (-)
                        if tem_antecessor_negativo:  # Se encontrou antecessor marcado com (-)
                            vertices_negativos.add(w)  # Marca w com (-)
                            mudou_negativo = True  # Indica que houve mudança, precisa continuar loop
                
                if mudou_negativo:  # Se houve mudança na marcação (-)
                    self.historico_passos.append({  # Registra passo de propagação (-) no histórico
                        'passo': f'{i}.3',  # Identificador do sub-passo de propagação negativa
                        'descricao': f'Propagar (-): marcar antecessores de vértices marcados (-)',  # Descrição da propagação
                        'V_atual': V.copy(),  # Estado atual dos vértices não processados
                        'componentes': componentes.copy(),  # Componentes encontradas até agora
                        'vertices_positivos': vertices_positivos.copy(),  # Vértices marcados com (+) (inalterado neste passo)
                        'vertices_negativos': vertices_negativos.copy()  # Vértices marcados com (-) após propagação
                    })
            
            # Se vértices marcados com (+) e (-) simultaneamente
            componente_atual = vertices_positivos.intersection(vertices_negativos)  # Calcula interseção entre vértices marcados (+) e (-)
            
            if componente_atual:  # Se existe interseção (componente fortemente conexa encontrada)
                componentes.append(componente_atual)  # Adiciona componente à lista de componentes encontradas
                # Remover vértices da componente de V
                V = V - componente_atual  # Remove vértices da componente do conjunto de vértices não processados
                
                self.historico_passos.append({  # Registra descoberta da componente no histórico
                    'passo': f'{i}.4',  # Identificador do passo de finalização
                    'descricao': f'Componente {i} encontrada: {sorted(componente_atual)}',  # Descrição da componente encontrada
                    'V_atual': V.copy(),  # Estado atualizado de V (sem a componente encontrada)
                    'componentes': componentes.copy(),  # Lista atualizada de todas as componentes
                    'vertices_positivos': vertices_positivos.copy(),  # Vértices que estavam marcados com (+)
                    'vertices_negativos': vertices_negativos.copy(),  # Vértices que estavam marcados com (-)
                    'componente_encontrada': componente_atual  # A componente específica que foi encontrada
                })
            else:  # Se não há interseção (caso especial que não deveria acontecer normalmente)
                # Caso não haja interseção (não deveria acontecer se v está marcado com ambos)
                componente_atual = {v}  # Cria componente com apenas o vértice escolhido
                componentes.append(componente_atual)  # Adiciona componente isolada à lista
                V = V - componente_atual  # Remove vértice de V
                
                self.historico_passos.append({  # Registra componente isolada no histórico
                    'passo': f'{i}.4',  # Identificador do passo
                    'descricao': f'Componente {i} (isolada): {sorted(componente_atual)}',  # Descrição da componente isolada
                    'V_atual': V.copy(),  # Estado atualizado de V
                    'componentes': componentes.copy(),  # Lista atualizada de componentes
                    'vertices_positivos': vertices_positivos.copy(),  # Estado das marcações (+)
                    'vertices_negativos': vertices_negativos.copy(),  # Estado das marcações (-)
                    'componente_encontrada': componente_atual  # Componente encontrada (isolada)
                })
            
            # Desmarcar todos os vértices de V (para próxima iteração)
            if V:  # Se ainda existem vértices não processados
                self.historico_passos.append({  # Registra desmarcação para próxima iteração
                    'passo': f'{i}.5',  # Identificador do passo de limpeza
                    'descricao': f'Desmarcar todos os vértices restantes de V',  # Descrição da desmarcação
                    'V_atual': V.copy(),  # Vértices que ainda precisam ser processados
                    'componentes': componentes.copy(),  # Componentes encontradas até agora
                    'vertices_positivos': set(),  # Limpa marcações (+) para próxima iteração
                    'vertices_negativos': set()  # Limpa marcações (-) para próxima iteração
                })
        
        return componentes, self.historico_passos  # Retorna todas as componentes encontradas e histórico completo
    
    def executar_proximo_passo(self):  # Método para executar algoritmo de forma interativa passo-a-passo
        """Executa o próximo passo do algoritmo interativamente"""
        if not hasattr(self, '_estado_interativo'):  # Se ainda não foi inicializado o estado interativo
            # Inicializar estado interativo
            self._estado_interativo = {  # Dicionário que mantém estado do algoritmo interativo
                'V': set(self.vertices),  # Conjunto de vértices ainda não processados
                'componentes': [],  # Lista de componentes encontradas
                'i': 0,  # Contador de iterações/componentes
                'fase': 'inicializacao',  # Fase atual: 'inicializacao', 'escolha', 'propaga_pos', 'propaga_neg', 'finaliza'
                'vertices_positivos': set(),  # Vértices marcados com (+) na iteração atual
                'vertices_negativos': set(),  # Vértices marcados com (-) na iteração atual
                'v_escolhido': None,  # Vértice escolhido na iteração atual
                'mudou_positivo': False,  # Flag se houve mudança na propagação (+)
                'mudou_negativo': False,  # Flag se houve mudança na propagação (-)
                'finalizado': False  # Flag se o algoritmo foi finalizado
            }
            self.historico_passos = []
            
            # Passo inicial do algoritmo interativo
            self.historico_passos.append({  # Adiciona primeiro passo ao histórico
                'passo': 0,  # Identificador numérico do passo inicial
                'descricao': 'Inicialização do Algoritmo de Roy',  # Descrição explicativa do que acontece
                'V_atual': self._estado_interativo['V'].copy(),  # Snapshot do conjunto V atual
                'componentes': [],  # Lista vazia de componentes (ainda não encontramos nenhuma)
                'vertices_positivos': set(),  # Conjunto vazio de vértices marcados (+) no início
                'vertices_negativos': set(),  # Conjunto vazio de vértices marcados (-) no início
                'fase': 'inicializacao'  # Fase inicial do algoritmo interativo
            })
            return "Algoritmo inicializado", False  # Retorna mensagem e flag indicando não finalizado
        
        # Recupera estado atual para manipulação
        estado = self._estado_interativo  # Referência ao dicionário de estado interativo
        
        # Verifica se algoritmo já foi finalizado
        if estado['finalizado']:  # Se flag de finalização está ativa
            return "Algoritmo já finalizado", True  # Retorna mensagem e flag de finalizado
        
        # Verifica se não há mais vértices para processar
        if not estado['V']:  # Se conjunto V está vazio (todos vértices processados)
            estado['finalizado'] = True  # Marca algoritmo como finalizado
            return "Algoritmo finalizado - todos os vértices processados", True  # Retorna mensagem final
        
        # FASE DE INICIALIZAÇÃO DE NOVA ITERAÇÃO
        if estado['fase'] == 'inicializacao':  # Se estamos iniciando nova iteração do algoritmo
            # Começar nova iteração/componente
            estado['i'] += 1  # Incrementa contador de iteração (número da componente sendo processada)
            
            # ESCOLHA DO VÉRTICE INICIAL DA ITERAÇÃO
            # Estratégia: usa vértice personalizado se disponível, senão escolhe automaticamente
            if self.vertice_inicial_personalizado and self.vertice_inicial_personalizado in estado['V']:  # Se há vértice personalizado válido
                estado['v_escolhido'] = self.vertice_inicial_personalizado  # Usa vértice escolhido pelo usuário
                self.vertice_inicial_personalizado = None  # Remove personalização após uso (só vale para primeira iteração)
            else:
                estado['v_escolhido'] = next(iter(estado['V']))  # Escolha automática: pega primeiro vértice disponível
            
            # MARCAÇÃO INICIAL DO VÉRTICE ESCOLHIDO
            # Roy marca o vértice escolhido simultaneamente com (+) e (-) 
            estado['vertices_positivos'] = {estado['v_escolhido']}  # Marca vértice escolhido com (+)
            estado['vertices_negativos'] = {estado['v_escolhido']}  # Marca vértice escolhido com (-)
            estado['fase'] = 'escolha'  # Muda para fase de escolha (passo concluído)
            
            # Registra passo no histórico
            self.historico_passos.append({  # Adiciona registro do passo ao histórico
                'passo': f'{estado["i"]}.1',  # Identificador: iteração.subpasso
                'descricao': f'Escolher vértice {estado["v_escolhido"]} e marcar com (+) e (-)',  # Descrição do que foi feito
                'V_atual': estado['V'].copy(),  # Snapshot dos vértices ainda não processados
                'componentes': estado['componentes'].copy(),  # Snapshot das componentes já encontradas
                'vertices_positivos': estado['vertices_positivos'].copy(),  # Snapshot das marcações (+)
                'vertices_negativos': estado['vertices_negativos'].copy(),  # Snapshot das marcações (-)
                'vertice_escolhido': estado['v_escolhido'],
                'fase': 'escolha'
            })
            
            return f"Vértice {estado['v_escolhido']} escolhido e marcado com (+) e (-)", False
            
        elif estado['fase'] == 'escolha':
            # Iniciar propagação (+)
            estado['fase'] = 'propaga_pos'
            return "Iniciando propagação (+) - marcar sucessores", False
            
        elif estado['fase'] == 'propaga_pos':
            # Executar uma iteração de propagação (+)
            # Marcar com (+) vértices que tenham sucessor marcado com (+)
            mudou_positivo = False
            
            # Para cada vértice w em V não marcado com (+) - APENAS UM POR VEZ
            for w in estado['V']:
                if w not in estado['vertices_positivos']:
                    # Verificar se w tem sucessor marcado com (+)
                    vizinhos_w = self.grafo.vizinhos(w)
                    tem_sucessor_positivo = False
                    for sucessor in vizinhos_w:
                        if sucessor in estado['vertices_positivos']:
                            tem_sucessor_positivo = True
                            break
                    
                    # Se w tem sucessor marcado (+), marcar w com (+) e PARAR
                    if tem_sucessor_positivo:
                        estado['vertices_positivos'].add(w)
                        mudou_positivo = True
                        break  # PARA aqui para mostrar apenas UM vértice por vez
            
            if mudou_positivo:
                self.historico_passos.append({
                    'passo': f'{estado["i"]}.2',
                    'descricao': f'Propagar (+): marcar sucessores de vértices marcados (+)',
                    'V_atual': estado['V'].copy(),
                    'componentes': estado['componentes'].copy(),
                    'vertices_positivos': estado['vertices_positivos'].copy(),
                    'vertices_negativos': estado['vertices_negativos'].copy(),
                    'fase': 'propaga_pos'
                })
                return f"Propagação (+): {len(estado['vertices_positivos'])} vértices marcados", False
            else:
                # Finalizada propagação (+), iniciar propagação (-)
                estado['fase'] = 'propaga_neg'
                return "Propagação (+) finalizada. Iniciando propagação (-)", False
                
        elif estado['fase'] == 'propaga_neg':
            # Executar uma iteração de propagação (-)
            # Marcar com (-) vértices que tenham antecessor marcado com (-)
            mudou_negativo = False
            
            # Para cada vértice w em V não marcado com (-) - APENAS UM POR VEZ
            for w in estado['V']:
                if w not in estado['vertices_negativos']:
                    # Verificar se w tem antecessor marcado com (-)
                    # Um antecessor de w é um vértice que aponta para w
                    tem_antecessor_negativo = False
                    
                    # Procurar por vértices que apontam para w
                    for possivel_antecessor in estado['vertices_negativos']:
                        if possivel_antecessor in estado['V']:
                            vizinhos_antecessor = self.grafo.vizinhos(possivel_antecessor)
                            for sucessor in vizinhos_antecessor:
                                if sucessor == w:
                                    tem_antecessor_negativo = True
                                    break
                        if tem_antecessor_negativo:
                            break
                    
                    # Se w tem antecessor marcado (-), marcar w com (-) e PARAR
                    if tem_antecessor_negativo:
                        estado['vertices_negativos'].add(w)
                        mudou_negativo = True
                        break  # PARA aqui para mostrar apenas UM vértice por vez
            
            if mudou_negativo:
                self.historico_passos.append({
                    'passo': f'{estado["i"]}.3',
                    'descricao': f'Propagar (-): marcar antecessores de vértices marcados (-)',
                    'V_atual': estado['V'].copy(),
                    'componentes': estado['componentes'].copy(),
                    'vertices_positivos': estado['vertices_positivos'].copy(),
                    'vertices_negativos': estado['vertices_negativos'].copy(),
                    'fase': 'propaga_neg'
                })
                return f"Propagação (-): {len(estado['vertices_negativos'])} vértices marcados", False
            else:
                # Finalizada propagação (-), encontrar componente
                estado['fase'] = 'finaliza'
                return "Propagação (-) finalizada. Encontrando componente", False
                
        elif estado['fase'] == 'finaliza':
            # Encontrar componente
            componente_atual = estado['vertices_positivos'].intersection(estado['vertices_negativos'])
            
            if componente_atual:
                estado['componentes'].append(componente_atual)
                estado['V'] = estado['V'] - componente_atual
                
                self.historico_passos.append({
                    'passo': f'{estado["i"]}.4',
                    'descricao': f'Componente {estado["i"]} encontrada: {sorted(componente_atual)}',
                    'V_atual': estado['V'].copy(),
                    'componentes': estado['componentes'].copy(),
                    'vertices_positivos': estado['vertices_positivos'].copy(),
                    'vertices_negativos': estado['vertices_negativos'].copy(),
                    'componente_encontrada': componente_atual,
                    'fase': 'finaliza'
                })
                
                # Resetar para próxima iteração
                estado['vertices_positivos'] = set()
                estado['vertices_negativos'] = set()
                estado['v_escolhido'] = None
                estado['fase'] = 'inicializacao'
                
                return f"Componente {estado['i']} encontrada: {sorted(componente_atual)}", False
            else:
                # Caso não haja interseção (não deveria acontecer)
                componente_atual = {estado['v_escolhido']}
                estado['componentes'].append(componente_atual)
                estado['V'] = estado['V'] - componente_atual
                estado['fase'] = 'inicializacao'
                return f"Componente isolada encontrada: {sorted(componente_atual)}", False
        
        return "Estado desconhecido", False
    
    def resetar_algoritmo(self):
        """Reseta o estado do algoritmo interativo"""
        if hasattr(self, '_estado_interativo'):
            delattr(self, '_estado_interativo')
        self.historico_passos = []
        # Limpa vértice inicial personalizado
        self.vertice_inicial_personalizado = None
    
    def obter_estado_atual(self):
        """Retorna o estado atual do algoritmo"""
        if not hasattr(self, '_estado_interativo'):
            return None
        
        estado = self._estado_interativo
        passo_info = {
            'V_atual': estado['V'],
            'componentes': estado['componentes'],
            'vertices_positivos': estado['vertices_positivos'],
            'vertices_negativos': estado['vertices_negativos'],
            'vertice_escolhido': estado.get('v_escolhido'),
            'fase': estado['fase'],
            'finalizado': estado['finalizado']
        }
        return passo_info
    
    def esta_finalizado(self):
        """Verifica se o algoritmo foi finalizado"""
        if not hasattr(self, '_estado_interativo'):
            return False
        return self._estado_interativo['finalizado']
    
    def obter_componentes_finais(self):
        """Retorna as componentes encontradas"""
        if not hasattr(self, '_estado_interativo'):
            return []
        return self._estado_interativo['componentes']
    
    def visualizar_passo(self, passo_info=None, fig=None, ax=None):
        """Visualiza um passo específico do algoritmo"""
        if fig is None or ax is None:
            fig, ax = plt.subplots(figsize=(14, 10))
        
        ax.clear()
        
        # Se não foi passado passo_info, usar estado atual
        if passo_info is None:
            passo_info = self.obter_estado_atual()
            if passo_info is None:
                ax.text(0.5, 0.5, 'Algoritmo não iniciado', transform=ax.transAxes, 
                       ha='center', va='center', fontsize=16)
                return fig, ax
        
        # Desenhar arestas
        for v in self.vertices:
            if v in self.operacoes.posicoes:
                x0, y0 = self.operacoes.posicoes[v]
                vizinhos = self.grafo.vizinhos(v)
                
                for w in vizinhos:
                    if w in self.operacoes.posicoes:
                        x1, y1 = self.operacoes.posicoes[w]
                        
                        # Calcular posição da seta
                        dx = x1 - x0
                        dy = y1 - y0
                        length = np.sqrt(dx**2 + dy**2)
                        
                        if length > 0:
                            # Normalizar
                            dx_norm = dx / length
                            dy_norm = dy / length
                            margin = 0.25
                            
                            x0_adj = x0 + dx_norm * margin
                            y0_adj = y0 + dy_norm * margin
                            x1_adj = x1 - dx_norm * margin
                            y1_adj = y1 - dy_norm * margin
                            
                            ax.plot([x0_adj, x1_adj], [y0_adj, y1_adj], 
                                   color='gray', linewidth=2, alpha=0.6)
                            ax.annotate('', xy=(x1_adj, y1_adj), xytext=(x0_adj, y0_adj),
                                       arrowprops=dict(arrowstyle='->', color='gray', lw=1.5))
        
        # Desenhar vértices com cores baseadas no estado
        for v in self.vertices:
            if v in self.operacoes.posicoes:
                x, y = self.operacoes.posicoes[v]
                
                # Determinar cor do vértice
                if v in passo_info.get('vertices_positivos', set()) and v in passo_info.get('vertices_negativos', set()):
                    cor = 'purple'  # Marcado com (+) e (-)
                    rotulo = f'{v}\n(+)(-)'
                elif v in passo_info.get('vertices_positivos', set()):
                    cor = 'lightgreen'  # Marcado com (+)
                    rotulo = f'{v}\n(+)'
                elif v in passo_info.get('vertices_negativos', set()):
                    cor = 'lightcoral'  # Marcado com (-)
                    rotulo = f'{v}\n(-)'
                elif v in passo_info.get('V_atual', set()):
                    cor = 'lightblue'  # Não processado
                    rotulo = v
                else:
                    cor = 'lightgray'  # Já processado
                    rotulo = v
                
                # Destacar vértice escolhido
                if v == passo_info.get('vertice_escolhido'):
                    tamanho = 1500
                    edge_color = 'red'
                    edge_width = 3
                else:
                    tamanho = 1200
                    edge_color = 'black'
                    edge_width = 2
                
                ax.scatter(x, y, s=tamanho, c=cor, edgecolors=edge_color, 
                          linewidths=edge_width, zorder=10)
                ax.text(x, y, rotulo, fontsize=10, fontweight='bold',
                       ha='center', va='center', zorder=11)
        
        # Título e informações
        fase_desc = {
            'inicializacao': 'Inicializando nova iteração',
            'escolha': 'Vértice escolhido e marcado',
            'propaga_pos': 'Propagando marcação (+)',
            'propaga_neg': 'Propagando marcação (-)',
            'finaliza': 'Finalizando componente'
        }
        
        fase_atual = passo_info.get('fase', 'desconhecida')
        titulo = f"Algoritmo de Roy - {fase_desc.get(fase_atual, 'Fase desconhecida')}"
        if passo_info.get('vertice_escolhido'):
            titulo += f"\nVértice atual: {passo_info['vertice_escolhido']}"
        
        ax.set_title(titulo, fontsize=14, fontweight='bold', pad=20)
        
        # Informações do estado atual
        info_text = f"V (não processados): {sorted(passo_info.get('V_atual', set()))}\n"
        info_text += f"Componentes encontradas: {len(passo_info.get('componentes', []))}"
        
        if passo_info.get('componente_encontrada'):
            info_text += f"\nNova componente: {sorted(passo_info['componente_encontrada'])}"
        
        ax.text(0.02, 0.98, info_text, transform=ax.transAxes, fontsize=10,
               verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        # Legenda
        legenda_elementos = [
            mpatches.Patch(color='lightblue', label='Não processado'),
            mpatches.Patch(color='lightgreen', label='Marcado (+)'),
            mpatches.Patch(color='lightcoral', label='Marcado (-)'),
            mpatches.Patch(color='purple', label='Marcado (+) e (-)'),
            mpatches.Patch(color='lightgray', label='Processado')
        ]
        ax.legend(handles=legenda_elementos, loc='upper right', fontsize=9)
        
        ax.set_xlim(-5, 5)
        ax.set_ylim(-4, 4)
        ax.axis('off')
        
        return fig, ax
    
    def executar_algoritmo_com_visualizacao(self):
        """Executa o algoritmo completo com visualização passo a passo"""
        componentes, historico = self.algoritmo_roy_passo_a_passo()
        
        print("=== ALGORITMO DE ROY - COMPONENTES CONEXAS ===")
        print(f"Grafo com {len(self.vertices)} vértices: {self.vertices}")
        print()
        
        # Mostrar cada passo
        for passo_info in historico:
            print(f"Passo {passo_info['passo']}: {passo_info['descricao']}")
            
            if passo_info.get('vertice_escolhido'):
                print(f"  Vértice escolhido: {passo_info['vertice_escolhido']}")
            
            if passo_info.get('vertices_positivos'):
                print(f"  Vértices (+): {sorted(passo_info['vertices_positivos'])}")
            
            if passo_info.get('vertices_negativos'):
                print(f"  Vértices (-): {sorted(passo_info['vertices_negativos'])}")
            
            if passo_info.get('componente_encontrada'):
                print(f"  ✓ Componente encontrada: {sorted(passo_info['componente_encontrada'])}")
            
            print(f"  V restante: {sorted(passo_info['V_atual'])}")
            print()
        
        # Mostrar resultado final
        print("=== RESULTADO FINAL ===")
        print(f"Total de componentes conexas: {len(componentes)}")
        for i, comp in enumerate(componentes, 1):
            print(f"Componente {i}: {sorted(comp)} - Tamanho: {len(comp)}")
        
        # Análise de conectividade
        if len(componentes) == 1:
            print("CONCLUSÃO: O grafo É fortemente conexo")
        else:
            print("CONCLUSÃO: O grafo NÃO é fortemente conexo")
        
        return componentes, historico
    
    def visualizar_componentes_resultado(self, componentes):
        """Visualiza o resultado final com componentes coloridas"""
        fig, ax = plt.subplots(figsize=(12, 8))
        
        cores_componentes = ['red', 'green', 'blue', 'orange', 'purple', 'brown', 'pink', 'cyan']
        
        # Desenhar arestas
        for v in self.vertices:
            if v in self.operacoes.posicoes:
                x0, y0 = self.operacoes.posicoes[v]
                vizinhos = self.grafo.vizinhos(v)
                
                for w in vizinhos:
                    if w in self.operacoes.posicoes:
                        x1, y1 = self.operacoes.posicoes[w]
                        
                        dx = x1 - x0
                        dy = y1 - y0
                        length = np.sqrt(dx**2 + dy**2)
                        
                        if length > 0:
                            dx_norm = dx / length
                            dy_norm = dy / length
                            margin = 0.25
                            
                            x0_adj = x0 + dx_norm * margin
                            y0_adj = y0 + dy_norm * margin
                            x1_adj = x1 - dx_norm * margin
                            y1_adj = y1 - dy_norm * margin
                            
                            ax.plot([x0_adj, x1_adj], [y0_adj, y1_adj], 
                                   color='darkblue', linewidth=2, alpha=0.8)
                            ax.annotate('', xy=(x1_adj, y1_adj), xytext=(x0_adj, y0_adj),
                                       arrowprops=dict(arrowstyle='->', color='darkblue', lw=2))
        
        # Desenhar vértices coloridos por componente
        legenda_elementos = []
        for i, componente in enumerate(componentes):
            cor = cores_componentes[i % len(cores_componentes)]
            legenda_elementos.append(mpatches.Patch(color=cor, label=f'Componente {i+1}: {sorted(componente)}'))
            
            for v in componente:
                if v in self.operacoes.posicoes:
                    x, y = self.operacoes.posicoes[v]
                    ax.scatter(x, y, s=1200, c=cor, edgecolors='black', linewidths=2, zorder=10)
                    ax.text(x, y, v, fontsize=12, fontweight='bold', color='white',
                           ha='center', va='center', zorder=11)
        
        ax.set_title(f"Resultado do Algoritmo de Roy\n{len(componentes)} Componentes Fortemente Conexas", 
                    fontsize=14, fontweight='bold', pad=20)
        ax.legend(handles=legenda_elementos, loc='upper left', bbox_to_anchor=(0, 1), fontsize=10)
        ax.set_xlim(-5, 5)
        ax.set_ylim(-4, 4)
        ax.axis('off')
        
        plt.tight_layout()
        plt.show()
        
        return fig, ax