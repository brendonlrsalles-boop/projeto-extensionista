# Calculadora de Tempo Médio de Contratos

Aplicação Python para calcular o tempo médio que itens ficam dentro de contratos, baseando-se em arquivos Excel de entregas e retiradas.

## Estrutura do Projeto

```
CALCULO-MEDIA-EXCEL/
├── app.py                 # Aplicação principal
├── index.html            # Página inicial do projeto
├── requirements.txt       # Dependências
├── README.md             # Este arquivo
├── data/
│   ├── entregas/         # Arquivos Excel de entregas
│   └── retiradas/        # Arquivos Excel de retiradas
└── output/               # Relatórios HTML gerados
```

## Instalação

1. Instale o Python (versão 3.8 ou superior)

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Como Usar

1. Coloque os arquivos Excel nas pastas:
   - `data/entregas/` - Arquivos Excel de entregas
   - `data/retiradas/` - Arquivos Excel de retiradas

2. Execute a aplicação:
```bash
python app.py
```

3. Abra o arquivo `index.html` no navegador para acessar a página inicial

4. Os relatórios HTML serão gerados na pasta `output/` e podem ser acessados através do `index.html`

## Funcionalidades

- **Página Inicial (index.html)**: Interface amigável para acessar o projeto
- Detecção automática de colunas nos arquivos Excel
- Cálculo de tempo médio de permanência dos contratos
- Categorização automática (Empresas vs Particulares)
- Relatório HTML interativo com gráficos
- Filtros avançados por status, categoria, período e estabelecimento
- Links claros entre página inicial e relatórios gerados

## Dependências

- pandas: Manipulação de dados
- openpyxl: Leitura de arquivos Excel
