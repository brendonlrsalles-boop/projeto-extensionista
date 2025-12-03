# 📊 Guia de Apresentação do Projeto
## Calculadora de Tempo Médio de Contratos - Home Care

---

## 🎯 1. INTRODUÇÃO E CONTEXTO

### O Problema
- Empresas de Home Care precisam acompanhar quanto tempo os equipamentos médicos ficam com cada cliente
- Dados estão espalhados em múltiplos arquivos Excel de entregas e retiradas
- Cálculo manual é trabalhoso e propenso a erros
- Diferenciar entre clientes empresas (Home Cares) e particulares é importante para análise

### A Solução
Sistema automatizado que:
- Processa múltiplos arquivos Excel automaticamente
- Calcula o tempo médio de permanência dos contratos
- Categoriza automaticamente (Empresas vs Particulares)
- Gera relatórios visuais interativos com gráficos

---

## 🛠️ 2. TECNOLOGIAS UTILIZADAS

### Backend (Processamento)
- **Python 3.8+**: Linguagem principal
- **Pandas**: Manipulação e análise de dados dos arquivos Excel
- **OpenPyXL**: Leitura de arquivos Excel (.xlsx, .xls)

### Frontend (Visualização)
- **HTML5**: Estrutura da página
- **CSS3**: Estilização moderna e responsiva
- **JavaScript**: Interatividade e filtros dinâmicos
- **Chart.js**: Gráficos interativos (via CDN)

### Estrutura
- **Git/GitHub**: Controle de versão e hospedagem do código

---

## 📁 3. ESTRUTURA DO PROJETO

```
relatorio-home-care/
├── app.py                 # Código principal (processamento)
├── index.html            # Página inicial do projeto
├── requirements.txt      # Dependências Python
├── README.md             # Documentação
├── .gitignore           # Arquivos ignorados pelo Git
├── executar.bat          # Script de execução (Windows)
├── data/
│   ├── entregas/        # Arquivos Excel de entregas
│   └── retiradas/       # Arquivos Excel de retiradas
└── output/              # Relatórios HTML gerados
```

---

## ⚙️ 4. FUNCIONALIDADES PRINCIPAIS

### 4.1 Detecção Automática
- **Colunas de Nome**: Identifica automaticamente colunas com nomes de clientes
- **Colunas de Data**: Detecta colunas com datas de entrega/retirada
- **Colunas de Contrato**: Encontra números de contrato
- **Colunas de Estabelecimento**: Identifica estabelecimentos

### 4.2 Processamento Inteligente
- **Matching de Contratos**: Faz correspondência entre entregas e retiradas
  - Primeiro tenta por número de contrato exato
  - Se não encontrar, tenta por nome do cliente
- **Limpeza de Dados**: Remove registros inválidos (NAN, ALOCAMA, etc.)
- **Normalização**: Corrige variações de nomes (ex: "NO" → "NOLAR")

### 4.3 Categorização Automática
- **Empresas (Home Cares)**: Identifica empresas por:
  - Palavras-chave (LTDA, HOME CARE, CLINICA, etc.)
  - Lista de nomes específicos conhecidos
- **Particulares**: Identifica pessoas físicas por:
  - Sobrenomes comuns brasileiros
  - Presença de números (CPF/CNPJ)
  - Padrões de nomenclatura

### 4.4 Relatórios Interativos
- **Estatísticas Gerais**: Total de contratos, empresas, particulares
- **Gráficos Visuais**:
  - Distribuição por Status (Encerrados vs Ativos)
  - Empresas vs Particulares
  - Contratos por Período
  - Tempo Médio por Categoria
- **Filtros Avançados**:
  - Por status (Encerrado/Ativo)
  - Por categoria (Empresa/Particular)
  - Por período (mês inicial e final)
  - Por estabelecimento
  - Por tempo mínimo/máximo

---

## 🔄 5. COMO FUNCIONA (FLUXO)

### Passo 1: Preparação dos Dados
1. Usuário coloca arquivos Excel nas pastas:
   - `data/entregas/` → Arquivos com dados de entregas
   - `data/retiradas/` → Arquivos com dados de retiradas

### Passo 2: Execução do Script
```bash
python app.py
```

### Passo 3: Processamento (app.py)
1. **Carregamento**: Lê todos os arquivos Excel das pastas
2. **Detecção**: Identifica automaticamente as colunas relevantes
3. **Limpeza**: Remove dados inválidos e normaliza nomes
4. **Matching**: Faz correspondência entre entregas e retiradas
5. **Cálculo**: Calcula tempo de permanência de cada contrato
6. **Categorização**: Classifica como Empresa ou Particular
7. **Geração**: Cria arquivo HTML com relatório interativo

### Passo 4: Visualização
1. Abre `index.html` no navegador
2. Acessa o relatório gerado em `output/`
3. Visualiza gráficos e estatísticas
4. Usa filtros para análises específicas

---

## 📊 6. EXEMPLO DE RESULTADOS

### Dados Processados
- **Total de Contratos**: X contratos
- **Empresas (Home Cares)**: Y contratos (Z%)
- **Particulares**: W contratos (V%)
- **Contratos Encerrados**: A contratos
- **Contratos Ativos**: B contratos
- **Tempo Médio**: C dias

### Visualizações
- Gráfico de pizza: Distribuição Empresas vs Particulares
- Gráfico de barras: Contratos por período mensal
- Gráfico de barras: Tempo médio por categoria
- Gráfico de rosca: Status dos contratos

---

## 🎓 7. PONTOS TÉCNICOS PARA DESTACAR

### Algoritmos e Lógica
1. **Matching Inteligente**: Sistema de correspondência em duas etapas (contrato → nome)
2. **Detecção Automática**: Uso de palavras-chave e validação de tipos
3. **Categorização por Padrões**: Análise de texto para identificar empresas vs particulares
4. **Processamento em Lote**: Processa múltiplos arquivos automaticamente

### Boas Práticas
1. **Código Limpo**: Sem comentários desnecessários, código direto
2. **Estrutura Organizada**: Separação clara de dados, código e output
3. **Tratamento de Erros**: Validação de dados e tratamento de exceções
4. **Interface Amigável**: HTML responsivo e intuitivo

### Diferenciais
1. **Automação Completa**: Do Excel ao relatório final
2. **Interatividade**: Filtros dinâmicos sem recarregar página
3. **Visualização Moderna**: Gráficos interativos e design profissional
4. **Escalabilidade**: Processa qualquer quantidade de arquivos

---

## 💡 8. COMO APRESENTAR (ROTEIRO)

### Abertura (1 min)
- "Este projeto resolve o problema de cálculo manual de tempo médio de contratos em empresas de Home Care"

### Problema (1 min)
- Mostrar a dificuldade de processar múltiplos arquivos Excel manualmente
- Explicar a necessidade de diferenciar empresas e particulares

### Solução (2 min)
- Demonstrar a execução: `python app.py`
- Mostrar o processamento em tempo real no terminal
- Explicar as etapas: carregamento → processamento → geração

### Funcionalidades (3 min)
- Abrir o `index.html` e mostrar a página inicial
- Abrir um relatório gerado
- Demonstrar os gráficos interativos
- Mostrar os filtros funcionando (mudar status, categoria, período)

### Tecnologias (1 min)
- Python para processamento
- Pandas para manipulação de dados
- HTML/CSS/JS para visualização
- Chart.js para gráficos

### Resultados (1 min)
- Mostrar estatísticas geradas
- Explicar insights possíveis (ex: "Empresas têm tempo médio maior")
- Mostrar como os filtros ajudam na análise

### Conclusão (1 min)
- Benefícios: economia de tempo, precisão, visualização clara
- Possíveis melhorias futuras
- Aplicabilidade em outros contextos

---

## 🎯 9. PONTOS FORTES PARA DESTACAR

### Técnicos
✅ Processamento automatizado de múltiplos arquivos  
✅ Detecção inteligente de colunas  
✅ Algoritmo de matching em duas etapas  
✅ Categorização automática por padrões  
✅ Interface web interativa  
✅ Código limpo e organizado  

### Práticos
✅ Economia de tempo (horas → segundos)  
✅ Redução de erros manuais  
✅ Visualização clara dos dados  
✅ Fácil de usar (apenas executar script)  
✅ Relatórios profissionais  

### Acadêmicos
✅ Aplicação prática de conceitos de programação  
✅ Manipulação de dados reais  
✅ Interface web moderna  
✅ Uso de bibliotecas profissionais (Pandas)  
✅ Projeto completo e funcional  

---

## 📝 10. PERGUNTAS FREQUENTES (FAQ)

### "Por que Python?"
- Linguagem ideal para manipulação de dados
- Biblioteca Pandas é padrão da indústria
- Código simples e legível

### "Como funciona a categorização?"
- Análise de padrões de texto
- Lista de palavras-chave conhecidas
- Identificação de indicadores (LTDA, HOME CARE, etc.)

### "E se os arquivos tiverem formatos diferentes?"
- O sistema detecta automaticamente as colunas
- Funciona com diferentes nomes de colunas
- Adapta-se a variações nos dados

### "Pode processar quantos arquivos?"
- Não há limite técnico
- Processa todos os arquivos nas pastas
- Ordena cronologicamente automaticamente

### "Os dados ficam seguros?"
- Processamento local (não envia dados para internet)
- Arquivos Excel não são modificados
- Apenas gera relatórios HTML

---

## 🚀 11. DEMONSTRAÇÃO PRÁTICA

### Script de Apresentação

1. **Mostrar a estrutura de pastas**
   ```
   - Mostrar data/entregas/ com arquivos Excel
   - Mostrar data/retiradas/ com arquivos Excel
   ```

2. **Executar o script**
   ```bash
   python app.py
   ```
   - Mostrar o processamento no terminal
   - Destacar as mensagens de progresso

3. **Abrir index.html**
   - Mostrar página inicial bonita
   - Explicar as instruções

4. **Abrir relatório gerado**
   - Mostrar estatísticas gerais
   - Interagir com os gráficos
   - Demonstrar filtros

5. **Mostrar código (opcional)**
   - Abrir app.py
   - Explicar funções principais
   - Mostrar organização do código

---

## 📚 12. CONCEITOS APLICADOS

### Programação
- Estruturas de dados (listas, dicionários)
- Funções e modularização
- Tratamento de exceções
- Processamento de arquivos

### Análise de Dados
- Manipulação de DataFrames (Pandas)
- Limpeza e normalização de dados
- Agregações e cálculos estatísticos
- Análise temporal

### Desenvolvimento Web
- HTML semântico
- CSS moderno (flexbox, grid, gradientes)
- JavaScript interativo
- Integração com bibliotecas externas (Chart.js)

### Engenharia de Software
- Organização de projeto
- Versionamento (Git)
- Documentação (README)
- Boas práticas de código

---

## ✅ CHECKLIST PARA APRESENTAÇÃO

- [ ] Testar execução do script antes
- [ ] Ter dados de exemplo prontos
- [ ] Abrir index.html e relatório no navegador
- [ ] Preparar explicação de cada funcionalidade
- [ ] Ter respostas prontas para perguntas comuns
- [ ] Mostrar código se solicitado
- [ ] Destacar pontos técnicos relevantes
- [ ] Enfatizar benefícios práticos

---

## 🎤 DICA FINAL

**Seja objetivo e prático!**
- Mostre funcionando, não apenas explique
- Demonstre os resultados visuais
- Enfatize a automação e economia de tempo
- Conecte com aplicações reais

**Boa apresentação! 🚀**

