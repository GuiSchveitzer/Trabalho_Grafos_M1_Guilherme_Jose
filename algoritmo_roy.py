import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from operacoes_grafo import OperacoesGrafo

class AlgoritmoRoy:
    '''Inicializa o algoritmo de Roy.'''
    def __init__(self, operacoes_grafo):
        self.operacoes = operacoes_grafo
        self.grafo = operacoes_grafo.grafo
        self.vertices = sorted(list(self.grafo.vertices))
        self.n = len(self.vertices)
        self.historico_passos = []
        
        self.vertice_inicial_personalizado = None
        
        self.vertice_para_indice = {v: i for i, v in enumerate(self.vertices)}
        self.indice_para_vertice = {i: v for i, v in enumerate(self.vertices)}
    
    def definir_vertice_inicial(self, vertice):
        '''Define um vértice específico para iniciar o algoritmo.'''
        if vertice in self.vertices:
            self.vertice_inicial_personalizado = vertice
        else:
            raise ValueError(f"Vértice '{vertice}' não existe no grafo")
        

    def algoritmo_roy_passo_a_passo(self):
        '''Implementa o Algoritmo de Roy para encontrar componentes fortemente conexas.'''
        if not self.vertices:
            return [], []
        
        self.historico_passos = []
        
        V = set(self.vertices)
        componentes = []
        i = 0
        
        self.historico_passos.append({
            'passo': 0,
            'descricao': 'Inicialização do Algoritmo de Roy',
            'V_atual': V.copy(),
            'componentes': [],
            'vertices_positivos': set(),
            'vertices_negativos': set()
        })
        
        while V:
            i += 1
            
            if self.vertice_inicial_personalizado and self.vertice_inicial_personalizado in V:
                v = self.vertice_inicial_personalizado
                self.vertice_inicial_personalizado = None
            else:
                v = next(iter(V))
            
            vertices_positivos = set()
            vertices_negativos = set()
            
            vertices_positivos.add(v)
            vertices_negativos.add(v)
            
            self.historico_passos.append({
                'passo': f'{i}.1',
                'descricao': f'Escolher vértice {v} e marcar com (+) e (-)',
                'V_atual': V.copy(),
                'componentes': componentes.copy(),
                'vertices_positivos': vertices_positivos.copy(),
                'vertices_negativos': vertices_negativos.copy(),
                'vertice_escolhido': v
            })
            
            mudou_positivo = True
            while mudou_positivo:
                mudou_positivo = False
                
                for w in V:
                    if w not in vertices_positivos:
                        vizinhos_w = self.grafo.vizinhos(w)
                        tem_sucessor_positivo = False
                        for sucessor in vizinhos_w:
                            if sucessor in vertices_positivos:
                                tem_sucessor_positivo = True
                                break
                        
                        if tem_sucessor_positivo:
                            vertices_positivos.add(w)
                            mudou_positivo = True
                
                if mudou_positivo:
                    self.historico_passos.append({
                        'passo': f'{i}.2',
                        'descricao': f'Propagar (+): marcar sucessores de vértices marcados (+)',
                        'V_atual': V.copy(),
                        'componentes': componentes.copy(),
                        'vertices_positivos': vertices_positivos.copy(),
                        'vertices_negativos': vertices_negativos.copy()
                    })
            
            mudou_negativo = True
            while mudou_negativo:
                mudou_negativo = False
                
                for w in V:
                    if w not in vertices_negativos:
                        tem_antecessor_negativo = False
                        
                        for possivel_antecessor in vertices_negativos:
                            if possivel_antecessor in V:
                                vizinhos_antecessor = self.grafo.vizinhos(possivel_antecessor)
                                for sucessor in vizinhos_antecessor:
                                    if sucessor == w:
                                        tem_antecessor_negativo = True
                                        break
                            if tem_antecessor_negativo:
                                break
                        
                        if tem_antecessor_negativo:
                            vertices_negativos.add(w)
                            mudou_negativo = True
                
                if mudou_negativo:
                    self.historico_passos.append({
                        'passo': f'{i}.3',
                        'descricao': f'Propagar (-): marcar antecessores de vértices marcados (-)',
                        'V_atual': V.copy(),
                        'componentes': componentes.copy(),
                        'vertices_positivos': vertices_positivos.copy(),
                        'vertices_negativos': vertices_negativos.copy()
                    })
            
            componente_atual = vertices_positivos.intersection(vertices_negativos)
            
            if componente_atual:
                componentes.append(componente_atual)
                V = V - componente_atual
                
                self.historico_passos.append({
                    'passo': f'{i}.4',
                    'descricao': f'Componente {i} encontrada: {sorted(componente_atual)}',
                    'V_atual': V.copy(),
                    'componentes': componentes.copy(),
                    'vertices_positivos': vertices_positivos.copy(),
                    'vertices_negativos': vertices_negativos.copy(),
                    'componente_encontrada': componente_atual
                })
            else:
                componente_atual = {v}
                componentes.append(componente_atual)
                V = V - componente_atual
                
                self.historico_passos.append({
                    'passo': f'{i}.4',
                    'descricao': f'Componente {i} (isolada): {sorted(componente_atual)}',
                    'V_atual': V.copy(),
                    'componentes': componentes.copy(),
                    'vertices_positivos': vertices_positivos.copy(),
                    'vertices_negativos': vertices_negativos.copy(),
                    'componente_encontrada': componente_atual
                })
            
            if V:
                self.historico_passos.append({
                    'passo': f'{i}.5',
                    'descricao': f'Desmarcar todos os vértices restantes de V',
                    'V_atual': V.copy(),
                    'componentes': componentes.copy(),
                    'vertices_positivos': set(),
                    'vertices_negativos': set()
                })
        
        return componentes, self.historico_passos
    
    def executar_proximo_passo(self):
        '''Executa o próximo passo do algoritmo interativamente.'''
        if not hasattr(self, '_estado_interativo'):
            self._estado_interativo = {
                'V': set(self.vertices),
                'componentes': [],
                'i': 0,
                'fase': 'inicializacao',
                'vertices_positivos': set(),
                'vertices_negativos': set(),
                'v_escolhido': None,
                'mudou_positivo': False,
                'mudou_negativo': False,
                'finalizado': False
            }
            self.historico_passos = []
            
            self.historico_passos.append({
                'passo': 0,
                'descricao': 'Inicialização do Algoritmo de Roy',
                'V_atual': self._estado_interativo['V'].copy(),
                'componentes': [],
                'vertices_positivos': set(),
                'vertices_negativos': set(),
                'fase': 'inicializacao'
            })
            return "Algoritmo inicializado", False
        
        estado = self._estado_interativo
        
        if estado['finalizado']:
            return "Algoritmo já finalizado", True
        
        if not estado['V']:
            estado['finalizado'] = True
            return "Algoritmo finalizado - todos os vértices processados", True
        
        if estado['fase'] == 'inicializacao':
            estado['i'] += 1
            
            if self.vertice_inicial_personalizado and self.vertice_inicial_personalizado in estado['V']:
                estado['v_escolhido'] = self.vertice_inicial_personalizado
                self.vertice_inicial_personalizado = None
            else:
                estado['v_escolhido'] = next(iter(estado['V']))
            
            estado['vertices_positivos'] = {estado['v_escolhido']}
            estado['vertices_negativos'] = {estado['v_escolhido']}
            estado['fase'] = 'escolha'
            
            self.historico_passos.append({
                'passo': f'{estado["i"]}.1',
                'descricao': f'Escolher vértice {estado["v_escolhido"]} e marcar com (+) e (-)',
                'V_atual': estado['V'].copy(),
                'componentes': estado['componentes'].copy(),
                'vertices_positivos': estado['vertices_positivos'].copy(),
                'vertices_negativos': estado['vertices_negativos'].copy(),
                'vertice_escolhido': estado['v_escolhido'],
                'fase': 'escolha'
            })
            
            return f"Vértice {estado['v_escolhido']} escolhido e marcado com (+) e (-)", False
            
        elif estado['fase'] == 'escolha':
            estado['fase'] = 'propaga_pos'
            return "Iniciando propagação (+) - marcar sucessores", False
            
        elif estado['fase'] == 'propaga_pos':
            mudou_positivo = False
            
            for w in estado['V']:
                if w not in estado['vertices_positivos']:
                    vizinhos_w = self.grafo.vizinhos(w)
                    tem_sucessor_positivo = False
                    for sucessor in vizinhos_w:
                        if sucessor in estado['vertices_positivos']:
                            tem_sucessor_positivo = True
                            break
                    
                    if tem_sucessor_positivo:
                        estado['vertices_positivos'].add(w)
                        mudou_positivo = True
                        break
            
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
                estado['fase'] = 'propaga_neg'
                return "Propagação (+) finalizada. Iniciando propagação (-)", False
                
        elif estado['fase'] == 'propaga_neg':
            mudou_negativo = False
            
            for w in estado['V']:
                if w not in estado['vertices_negativos']:
                    tem_antecessor_negativo = False
                    
                    for possivel_antecessor in estado['vertices_negativos']:
                        if possivel_antecessor in estado['V']:
                            vizinhos_antecessor = self.grafo.vizinhos(possivel_antecessor)
                            for sucessor in vizinhos_antecessor:
                                if sucessor == w:
                                    tem_antecessor_negativo = True
                                    break
                        if tem_antecessor_negativo:
                            break
                    
                    if tem_antecessor_negativo:
                        estado['vertices_negativos'].add(w)
                        mudou_negativo = True
                        break
            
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
                estado['fase'] = 'finaliza'
                return "Propagação (-) finalizada. Encontrando componente", False
                
        elif estado['fase'] == 'finaliza':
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
                
                estado['vertices_positivos'] = set()
                estado['vertices_negativos'] = set()
                estado['v_escolhido'] = None
                estado['fase'] = 'inicializacao'
                
                return f"Componente {estado['i']} encontrada: {sorted(componente_atual)}", False
            else:
                componente_atual = {estado['v_escolhido']}
                estado['componentes'].append(componente_atual)
                estado['V'] = estado['V'] - componente_atual
                estado['fase'] = 'inicializacao'
                return f"Componente isolada encontrada: {sorted(componente_atual)}", False
        
        return "Estado desconhecido", False
    
    def resetar_algoritmo(self):
        '''Reseta o estado do algoritmo interativo.'''
        if hasattr(self, '_estado_interativo'):
            delattr(self, '_estado_interativo')
        self.historico_passos = []
        self.vertice_inicial_personalizado = None
    
    def obter_estado_atual(self):
        '''Retorna o estado atual do algoritmo.'''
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
        """Verifica se o algoritmo foi finalizado."""
        if not hasattr(self, '_estado_interativo'):
            return False
        return self._estado_interativo['finalizado']
    
    def obter_componentes_finais(self):
        '''Retorna as componentes encontradas.'''
        if not hasattr(self, '_estado_interativo'):
            return []
        return self._estado_interativo['componentes']