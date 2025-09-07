# 📊 Interface Gráfica Interativa para Algoritmos em Grafos

## 🎯 **Visão Geral do Projeto**

Este projeto implementa uma **interface gráfica completa e interativa** para visualização e execução de algoritmos fundamentais em **Teoria dos Grafos**. O sistema suporta tanto **grafos dirigidos** quanto **não dirigidos**, oferecendo uma interface unificada com navegação passo-a-passo e manipulação dinâmica dos grafos.

### 🏆 **Características Principais**
- ✅ **Interface Unificada**: Sistema que adapta automaticamente os algoritmos disponíveis
- ✅ **Navegação Passo-a-Passo**: Visualização interativa da execução dos algoritmos  
- ✅ **Manipulação Dinâmica**: Adicionar/remover vértices e arestas em tempo real
- ✅ **Preservação de Estado**: Alternância entre tipos de grafo sem perda de dados
- ✅ **Drag & Drop**: Reorganização visual dos vértices por arrastar
- ✅ **Visualização Rica**: Cores, setas direcionais, pesos destacados

---

## 🔧 **Algoritmos Implementados**

### **Para Grafos NÃO Dirigidos:**
1. **🌲 PRIM** - Árvore Geradora Mínima
   - Encontra a árvore de custo mínimo que conecta todos os vértices
   - Visualização em tempo real da construção da árvore
   - Cálculo e exibição do peso total da AGM

2. **🔍 BFS** - Busca em Largura (Breadth-First Search)
   - Explora o grafo nível por nível a partir de um vértice inicial
   - Visualização da ordem de visitação dos vértices
   - Construção da árvore de busca

3. **🕳️ DFS** - Busca em Profundidade (Depth-First Search)
   - Explora o grafo em profundidade antes de retroceder
   - Visualização da ordem de visitação dos vértices
   - Construção da árvore de busca

### **Para Grafos DIRIGIDOS:**
1. **🔗 ROY** - Componentes Fortemente Conexas
   - Implementação do algoritmo Roy-Warshall adaptado
   - Identifica grupos de vértices mutuamente alcançáveis
   - Visualização das fases: propagação (+), propagação (-), finalização

2. **🔍 BFS** - Busca em Largura Direcionada
   - Adaptação do BFS para grafos direcionais
   - Respeita a direção dos arcos durante a busca

3. **🕳️ DFS** - Busca em Profundidade Direcionada
   - Adaptação do DFS para grafos direcionais
   - Respeita a direção dos arcos durante a busca

---

## 🏗️ **Arquitetura do Sistema**

### **Arquivo Principal:**
- **`interface_grafos_interativa.py`** (2160+ linhas) - Sistema completo unificado
  - Classe `SistemaUnificadoGrafos` - Coordenador principal
  - Interface adaptativa que muda conforme o tipo de grafo
  - Sistema de navegação passo-a-passo integrado
  - Comentários detalhados para facilitar compreensão acadêmica

### **Módulos de Algoritmos:**
- **`algoritmo_prim.py`** - Implementação completa do algoritmo PRIM com MST
- **`algoritmo_bfs.py`** - Busca em Largura com filas e histórico detalhado
- **`algoritmo_dfs.py`** - Busca em Profundidade recursiva com histórico completo
- **`algoritmo_roy.py`** - Algoritmo Roy-Warshall para componentes fortemente conexas

### **Estruturas de Dados:**
- **`operacoes_grafo.py`** - Operações CRUD para grafos (vértices e arestas)
- **`grafo.py`** - Estrutura base de dados do grafo com lista de adjacência

### **Arquivos de Suporte:**
- **`requirements.txt`** - Dependências Python do projeto
- **`TUTORIAL_PRATICO.md`** - Guia passo-a-passo de uso
- **`DOCUMENTACAO_DRAG_DROP.md`** - Documentação técnica do sistema drag & drop

---

## 🚀 **Como Executar**

### **Pré-requisitos:**
```bash
pip install matplotlib numpy tkinter
# ou
pip install -r requirements.txt
```

### **Execução Principal:**
```bash
# Interface completa e unificada
python interface_grafos_interativa.py
```

---

## 🎮 **Como Usar o Sistema**

### **1. 🔄 Alternância de Tipos:**
- Botão **"→ Dirigido"** / **"→ Não Dirigido"** no canto superior direito
- **Preserva automaticamente** o estado do grafo atual
- **Carrega o estado salvo** do tipo de destino (se existir)

### **2. 🎯 Execução de Algoritmos:**
- **Grafos Não Dirigidos**: Botões PRIM, BFS, DFS
- **Grafos Dirigidos**: Botões ROY, BFS, DFS
- **Seleção de vértice inicial** via dialog interativo
- **Execução automática** com geração do histórico de passos

### **3. 📽️ Navegação Passo-a-Passo:**
- **"Resetar"**: Volta ao estado inicial do algoritmo
- **"← Anterior"**: Passo anterior na execução
- **"Próximo →"**: Próximo passo na execução
- **"Final"**: Vai diretamente ao resultado final

### **4. ✏️ Manipulação do Grafo:**
- **"Add Vértice"**: Adiciona novo vértice com posição aleatória
- **"Add Aresta"**: Cria nova aresta entre dois vértices existentes
- **"Rem Vértice"**: Remove vértice e todas suas conexões
- **"Rem Aresta"**: Remove aresta específica entre dois vértices
- **"Limpar"**: Remove todos os vértices e arestas
- **"Info"**: Mostra estatísticas detalhadas do grafo

### **5. 🖱️ Interação Visual:**
- **Drag & Drop**: Clique e arraste vértices para reorganizar
- **Zoom/Pan**: Use controles padrão do matplotlib
- **Cores Dinâmicas**: Vértices e arestas mudam de cor conforme o algoritmo

---

## 🎨 **Sistema de Visualização**

### **Cores e Significados:**

#### **Grafos Não Dirigidos:**
- 🔵 **Azul Claro**: Vértices não visitados
- 🟢 **Verde**: Vértices visitados/na árvore
- 🟡 **Amarelo**: Vértice sendo processado atualmente
- ⚫ **Cinza**: Arestas não utilizadas
- 🔴 **Vermelho**: Arestas da árvore/caminho

#### **Grafos Dirigidos:**
- 🔴 **Vermelho Claro**: Vértices padrão
- 🟢 **Verde Claro**: Vértices marcados como (+) no Roy
- 🔴 **Vermelho Claro**: Vértices marcados como (-) no Roy
- 🟣 **Roxo**: Vértices marcados como (+) E (-) no Roy
- ⚪ **Cinza Claro**: Vértices já processados
- 🔵 **Azul Escuro**: Arcos direcionais simples
- 🟢 **Verde Escuro**: Arcos bidirecionais

### **Elementos Visuais:**
- **Setas Direcionais**: Mostram direção dos arcos em grafos dirigidos
- **Pesos em Caixas Amarelas**: Valores das arestas/arcos sempre visíveis
- **Bordas Destacadas**: Vértices importantes com bordas mais grossas
- **Tamanhos Variáveis**: Vértices ativos são maiores que os padrão

---

## 💡 **Inovações Técnicas Implementadas**

### **1. 🔄 Sistema de Preservação de Estado:**
```python
# Mantém estados separados para cada tipo de grafo
self.estado_nao_dirigido = {...}
self.estado_dirigido = {...}
```
- Permite alternar entre dirigido/não dirigido **sem perder dados**
- Cada tipo mantém seus próprios vértices, arestas e posições
- **Funcionalidade única** não encontrada em implementações básicas

### **2. 📱 Interface Adaptativa:**
```python
def criar_botoes_algoritmos(self):
    # Remove botões antigos e cria apropriados para o tipo atual
```
- **Interface muda automaticamente** baseada no tipo de grafo
- Botões aparecem/desaparecem conforme relevância
- **UX inteligente** que simplifica a experiência do usuário

### **3. 🔀 Navegação Unificada:**
```python
def proximo_passo(self, event):
    # Funciona tanto para Roy quanto algoritmos tradicionais
```
- **Mesmo sistema de navegação** para todos os algoritmos
- **Consistência de interface** independente da complexidade do algoritmo
- **Integração perfeita** entre diferentes tipos de busca

### **4. 🎯 Visualização Direcionada Inteligente:**
```python
def desenhar_aresta_dirigida(self, v, w, peso, ...):
    # Detecta automaticamente arestas bidirecionais
    # Ajusta posicionamento para evitar sobreposição
```
- **Detecção automática** de arcos bidirecionais
- **Posicionamento inteligente** das setas para evitar sobreposição
- **Visualização clara** mesmo em grafos complexos

---

## 🧪 **Exemplos de Grafos Incluídos**

### **Grafo Não Dirigido (11 vértices):**
```
Vértices: A, B, C, D, E, F, G, H, I, J, K
Arestas: A-B(4), A-D(2), B-C(3), B-E(5), C-F(6), D-E(1), 
         D-G(4), E-H(3), E-J(2), F-I(2), F-K(4), G-H(5), 
         H-I(3), I-K(1), J-K(6), B-J(7), C-J(4), A-G(8)
```
- **Grafo conectado** com 11 vértices e 18 arestas
- **Ideal para demonstrar** algoritmos de árvore geradora mínima
- **Complexidade suficiente** para visualizar diferenças entre BFS e DFS

### **Grafo Dirigido (5 vértices):**
```
Vértices: A, B, C, D, E
Arcos: A→B(1), B→C(2), C→A(3), A→D(4), D→E(5), E→A(6)
```
- **Grafo cíclico** com componentes fortemente conexas
- **Perfeito para demonstrar** o algoritmo de Roy
- **Estrutura clara** para entender direcionamento

---

## 📈 **Métricas de Qualidade**

### **Cobertura Funcional:**
- ✅ **4 algoritmos fundamentais** implementados
- ✅ **2 tipos de grafo** suportados  
- ✅ **Navegação passo-a-passo** completa
- ✅ **Manipulação dinâmica** de estruturas
- ✅ **Interface responsiva** e intuitiva

### **Qualidade de Código:**
- 📏 **2160+ linhas** no arquivo principal com comentários detalhados
- 🔧 **Funções auxiliares** para reduzir duplicação de código
- 📝 **Documentação inline completa** para defesa acadêmica
- 🎯 **Separação clara** de responsabilidades por módulos
- 💡 **Comentários educacionais** explicando cada linha importante

### **Experiência do Usuário:**
- 🖱️ **Interação intuitiva** com drag & drop preciso
- 🎨 **Visualização rica** com cores significativas por algoritmo
- 📱 **Interface adaptativa** que muda conforme contexto
- 🔄 **Feedback visual imediato** para todas as ações do usuário

---

## 🏆 **Pontos de Destaque para Apresentação**

### **1. 🌟 Complexidade Técnica Avançada:**
- Implementação completa do **algoritmo Roy-Warshall** (complexo e não trivial)
- **Sistema de navegação unificado** para diferentes tipos de algoritmos
- **Preservação inteligente de estado** entre alternâncias de tipo
- **Arquitetura modular** com separação clara de responsabilidades

### **2. 🎨 Interface Profissional:**
- **Design responsivo** com matplotlib e tkinter
- **Visualização clara** de grafos dirigidos vs não dirigidos
- **Feedback visual rico** durante execução dos algoritmos
- **Layout intuitivo** com botões organizados por frequência de uso

### **3. 💻 Engenharia de Software Sólida:**
- **Código completamente documentado** com 2160+ linhas comentadas
- **Reutilização eficiente** através de funções auxiliares
- **Interface consistente** independente da complexidade do algoritmo
- **Tratamento robusto de erros** com mensagens amigáveis

### **4. 🎯 Funcionalidades Inovadoras:**
- **Alternância dinâmica** entre tipos de grafo sem perda de dados
- **Navegação temporal** passo-a-passo integrada para todos algoritmos
- **Manipulação interativa** de estruturas em tempo real
- **Drag & drop matemáticamente preciso** para reorganização visual

---

## 🔍 **Detalhes de Implementação**

### **Estruturas de Dados:**
- **Lista de Adjacência**: Para representação eficiente do grafo
- **Dicionário de Posições**: Para coordenadas visuais dos vértices
- **Histórico de Passos**: Para navegação temporal nos algoritmos

### **Algoritmos Otimizados:**
- **PRIM**: Implementação com heap para O(E log V)
- **BFS**: Fila FIFO para exploração por níveis
- **DFS**: Recursão controlada para busca em profundidade
- **ROY**: Matriz de alcançabilidade com otimizações visuais

### **Padrões de Design:**
- **Strategy Pattern**: Para diferentes algoritmos
- **Observer Pattern**: Para atualizações de interface
- **State Pattern**: Para gerenciar estados do sistema

---

## 📚 **Referências e Fundamentos Teóricos**

### **Bibliografia Base:**
- **Cormen et al.** - "Introduction to Algorithms" (PRIM, BFS, DFS)
- **Sedgewick** - "Algorithms" (Estruturas de Grafos)
- **Roy-Warshall Algorithm** - Componentes Fortemente Conexas

### **Conceitos Aplicados:**
- **Teoria dos Grafos**: Representação, tipos, propriedades
- **Algoritmos Gulosos**: PRIM para árvore geradora mínima
- **Algoritmos de Busca**: BFS e DFS com variações
- **Componentes Conexas**: Roy para grafos direcionados

---

## 🎯 **Conclusão**

Este projeto demonstra uma implementação **completa e profissional** de algoritmos fundamentais em grafos, com foco em:

- ✅ **Qualidade técnica superior** na implementação dos algoritmos
- ✅ **Experiência do usuário excepcional** com interface rica e intuitiva  
- ✅ **Funcionalidades avançadas únicas** como preservação de estado
- ✅ **Documentação acadêmica completa** com comentários explicativos detalhados
- ✅ **Arquitetura escalável** preparada para extensões futuras

O sistema serve tanto como **ferramenta educacional avançada** para estudo aprofundado de algoritmos quanto como **demonstração técnica profissional** de capacidades de desenvolvimento em Python com interfaces gráficas interativas de alta qualidade.

**🎓 Sistema preparado para defesa acadêmica com documentação completa**
**💼 Código profissional pronto para portfólio técnico**
**🔬 Implementação científica rigorosa dos algoritmos clássicos**

---

**🚀 Desenvolvido com Python + Matplotlib + Tkinter**  
**📊 Interface Gráfica Interativa para Algoritmos em Grafos**  
**📧 Sistema pronto para demonstração e defesa acadêmica**
