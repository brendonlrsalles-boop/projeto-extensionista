import pandas as pd
import os
import json
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')


def detectar_colunas_nome(df):
    for col in df.columns:
        col_lower = str(col).lower()
        if any(palavra in col_lower for palavra in ['nome', 'name', 'pessoa', 'cliente', 'responsavel', 'paciente']):
            return col
    return df.columns[0]


def detectar_colunas_data(df):
    for col in df.columns:
        col_lower = str(col).lower()
        if any(palavra in col_lower for palavra in ['data', 'date', 'dia', 'entrega', 'retirada']):
            try:
                pd.to_datetime(df[col].dropna().iloc[0])
                return col
            except:
                continue
    return None


def detectar_coluna_contrato(df):
    for col in df.columns:
        col_lower = str(col).lower()
        if any(palavra in col_lower for palavra in ['contrato', 'contract', 'numero', 'numero_contrato', 'codigo', 'id_contrato']):
            return col
    return None


def detectar_coluna_estabelecimento(df):
    for col in df.columns:
        col_lower = str(col).lower()
        if any(palavra in col_lower for palavra in ['estabelecimento', 'empresa', 'cliente', 'loja', 'filial', 'unidade']):
            return col
    return None


def converter_periodo_para_data(pasta):
    try:
        mes, ano = pasta.split('-')
        return datetime(int(ano), int(mes), 1)
    except:
        return datetime(1900, 1, 1)


def carregar_todos_arquivos(pasta_entregas="data/entregas", pasta_retiradas="data/retiradas"):
    print("Carregando arquivos Excel...")
    
    arquivos_entregas = []
    if os.path.exists(pasta_entregas):
        for root, dirs, files in os.walk(pasta_entregas):
            for file in files:
                if file.endswith(('.xlsx', '.xls')):
                    pasta = root.split(os.sep)[-1]
                    arquivos_entregas.append((pasta, file, os.path.join(root, file)))
    
    arquivos_entregas.sort(key=lambda x: converter_periodo_para_data(x[0]))
    
    print(f"Arquivos de entregas encontrados: {len(arquivos_entregas)}")
    
    dfs_entregas = []
    for pasta, arquivo, caminho in arquivos_entregas:
        try:
            df = pd.read_excel(caminho)
            df['pasta_origem'] = pasta
            dfs_entregas.append(df)
            print(f"  OK - {arquivo} ({len(df)} registros)")
        except Exception as e:
            print(f"  ERRO - {arquivo}: {e}")
    
    arquivos_retiradas = []
    if os.path.exists(pasta_retiradas):
        for root, dirs, files in os.walk(pasta_retiradas):
            for file in files:
                if file.endswith(('.xlsx', '.xls')):
                    pasta = root.split(os.sep)[-1]
                    arquivos_retiradas.append((pasta, file, os.path.join(root, file)))
    
    arquivos_retiradas.sort(key=lambda x: converter_periodo_para_data(x[0]))
    
    print(f"Arquivos de retiradas encontrados: {len(arquivos_retiradas)}")
    
    dfs_retiradas = []
    for pasta, arquivo, caminho in arquivos_retiradas:
        try:
            df = pd.read_excel(caminho)
            df['pasta_origem'] = pasta
            dfs_retiradas.append(df)
            print(f"  OK - {arquivo} ({len(df)} registros)")
        except Exception as e:
            print(f"  ERRO - {arquivo}: {e}")
    
    if not dfs_entregas or not dfs_retiradas:
        return None, None
    
    entregas_df = pd.concat(dfs_entregas, ignore_index=True)
    retiradas_df = pd.concat(dfs_retiradas, ignore_index=True)
    
    return entregas_df, retiradas_df


def is_empresa(nome):
    nome_upper = nome.upper().strip()
    
    nomes_especificos_empresas = [
        'RICARDO RODRIGUES E M B - HOME CARE',
        '3E - HOME CARE', 
        'ALEXANDRE VERONEZ - HOME CARE',
        'ALEXANDRE VERONEZ',
        'EXPRESSA - HOME CARE',
        'GISLANE ALEIXO - HOME CARE',
        'NOLAR',
        'PLENO',
        'R.J.M - HOME CARE',
        'SOCIEDADE HOSPITALAR - HOME CARE',
        'CAMILA CRISTINA LUCAS - HOME CARE',
        'PREVCOR IPANEMA',
        '3E EQUIPE DE ENFERMAGEM ESPECIALIZADA',
        'EXPRESSA 92 ARTIGOS MEDICOHOSPITALARES',
        'GISLANE ALEIXO CAMPOS MACEDO',
        'R.J.M DE FREITAS',
        'SOCIEDADE HOSPITALAR 4 DE JULHO',
        'CAMILA CRISTINA LUCAS 4051662',
        'CARLA GUIMARAES TOQUUS',
        'HIL',
        'LIVIA CLAUDIA VENTURA',
        '55.071.589',
        'CARLA GUIMARAES TOQUERO',
        '35416235861'
    ]
    
    if any(nome_especifico in nome_upper for nome_especifico in nomes_especificos_empresas):
        return True
    
    nomes_excluir = ['NAN', 'AMANDIO']
    if any(nome_excluir in nome_upper for nome_excluir in nomes_excluir):
        return False
    
    indicadores_empresa = [
        'LTDA', 'S.A.', 'EIRELI', 'ME', 'EPP', 'SOCIEDADE', 'SERVICOS', 
        'HOME CARE', 'CARE', 'SAUDE', 'MEDICINA', 'HOSPITAL', 'CLINICA',
        'ASSISTENCIA', 'ATENDIMENTO', 'ENFERMAGEM', 'EQUIPE', 'PRODUTOS',
        'DISTRIBUIDORA', 'COMERCIAL', 'INDUSTRIA', 'TECNOLOGIA', 'SISTEMAS',
        'CONSULTORIA', 'ADMINISTRACAO', 'GESTAO', 'PLANOS', 'BENEFICIOS',
        'FUNDACAO', 'INSTITUTO', 'ASSOCIACAO', 'COOPERATIVA', 'UNIAO',
        'FEDERACAO', 'CONSORCIO', 'GRUPO', 'HOLDING', 'EMPRESA',
        'CORPORACAO', 'ORGANIZACAO', 'ENTIDADE', 'ORGAO', 'DEPARTAMENTO',
        'SECRETARIA', 'MINISTERIO', 'GOVERNO', 'PREFEITURA', 'ESTADO',
        'MUNICIPIO', 'AUTARQUIA', 'FUNDACAO', 'ONG', 'OSCIP',
        'CUIDADOS', 'DOMUS', 'INSTITUTO', 'MUTUA', 'QUALIT'
    ]
    
    tem_indicador_empresa = any(indicator in nome_upper for indicator in indicadores_empresa)
    tem_numeros = any(char.isdigit() for char in nome)
    
    indicadores_pessoa_fisica = [
        'SILVA', 'SANTOS', 'OLIVEIRA', 'SOUZA', 'RODRIGUES', 'FERREIRA',
        'ALVES', 'PEREIRA', 'LIMA', 'GOMES', 'COSTA', 'RIBEIRO',
        'MARTINS', 'CARVALHO', 'ALMEIDA', 'LOPES', 'SOARES', 'FERNANDES',
        'VIEIRA', 'BARBOSA', 'ROCHA', 'DIAS', 'MONTEIRO', 'CARDOSO',
        'REIS', 'MOREIRA', 'TEIXEIRA', 'MELO', 'NASCIMENTO', 'FREITAS',
        'MENDES', 'MACHADO', 'ARAUJO', 'RAMOS', 'NUNES', 'CAVALCANTI',
        'ANDRADE', 'CORREIA', 'BEZERRA', 'PINTO', 'DUARTE', 'CAMPOS',
        'MARQUES', 'VASCONCELOS', 'SILVEIRA', 'CUNHA', 'MIRANDA', 'TORRES'
    ]
    
    tem_apenas_sobrenomes = any(sobrenome in nome_upper for sobrenome in indicadores_pessoa_fisica) and not tem_indicador_empresa
    
    if tem_indicador_empresa and not tem_numeros:
        return True
    elif tem_apenas_sobrenomes or tem_numeros:
        return False
    else:
        if len(nome.split()) <= 3 and not any(char.isdigit() for char in nome):
            return False
        else:
            return True


def calcular_tempo_medio_contratos(entregas_df, retiradas_df, data_fim_periodo=None):
    print("Calculando tempo médio dos contratos...")
    
    if data_fim_periodo is None:
        data_fim_periodo = pd.Timestamp('2025-10-31')
    
    col_nome_entregas = detectar_colunas_nome(entregas_df)
    col_nome_retiradas = detectar_colunas_nome(retiradas_df)
    col_data_entregas = detectar_colunas_data(entregas_df)
    col_data_retiradas = detectar_colunas_data(retiradas_df)
    col_contrato_entregas = detectar_coluna_contrato(entregas_df)
    col_contrato_retiradas = detectar_coluna_contrato(retiradas_df)
    col_estabelecimento_entregas = detectar_coluna_estabelecimento(entregas_df)
    
    entregas_df[col_data_entregas] = pd.to_datetime(entregas_df[col_data_entregas])
    retiradas_df[col_data_retiradas] = pd.to_datetime(retiradas_df[col_data_retiradas])
    
    entregas_validas = entregas_df[entregas_df[col_data_entregas] >= pd.Timestamp('1900-01-01')]
    retiradas_validas = retiradas_df[retiradas_df[col_data_retiradas] >= pd.Timestamp('1900-01-01')]
    
    mask_alocama_entregas = entregas_validas[col_nome_entregas].str.contains('ALOCAMA', case=False, na=False)
    mask_alocama_retiradas = retiradas_validas[col_nome_retiradas].str.contains('ALOCAMA', case=False, na=False)
    
    mask_excluir_entregas = (
        entregas_validas[col_nome_entregas].str.contains('NAN', case=False, na=False) |
        entregas_validas[col_nome_entregas].str.contains('AMANDIO', case=False, na=False)
    )
    mask_excluir_retiradas = (
        retiradas_validas[col_nome_retiradas].str.contains('NAN', case=False, na=False) |
        retiradas_validas[col_nome_retiradas].str.contains('AMANDIO', case=False, na=False)
    )
    
    entregas_limpas = entregas_validas[~mask_alocama_entregas & ~mask_excluir_entregas].copy()
    retiradas_limpas = retiradas_validas[~mask_alocama_retiradas & ~mask_excluir_retiradas].copy()
    
    entregas_limpas[col_nome_entregas] = entregas_limpas[col_nome_entregas].str.replace('NO', 'NOLAR', case=False)
    entregas_limpas[col_nome_entregas] = entregas_limpas[col_nome_entregas].str.replace('PLENOLAR', 'PLENO', case=False)
    
    print(f"Registros válidos: Entregas: {len(entregas_limpas):,} | Retiradas: {len(retiradas_limpas):,}")
    
    resultados = []
    matches_por_contrato = 0
    matches_por_nome = 0
    contratos_abertos = 0
    
    retiradas_dict = {}
    for _, retirada in retiradas_limpas.iterrows():
        nome_retirada = str(retirada[col_nome_retiradas]).upper().strip()
        contrato_retirada = str(retirada[col_contrato_retiradas]) if col_contrato_retiradas and pd.notna(retirada[col_contrato_retiradas]) else ""
        data_retirada = retirada[col_data_retiradas]
        
        chave = (nome_retirada, contrato_retirada)
        if chave not in retiradas_dict:
            retiradas_dict[chave] = []
        retiradas_dict[chave].append((data_retirada, retirada))
    
    for _, entrega in entregas_limpas.iterrows():
        nome_entrega = str(entrega[col_nome_entregas]).upper().strip()
        
        if ('NAN' in nome_entrega or nome_entrega == 'NAN'):
            continue
            
        contrato_entrega = str(entrega[col_contrato_entregas]) if col_contrato_entregas and pd.notna(entrega[col_contrato_entregas]) else ""
        data_entrega = entrega[col_data_entregas]
        estabelecimento = str(entrega[col_estabelecimento_entregas]) if col_estabelecimento_entregas and pd.notna(entrega[col_estabelecimento_entregas]) else "N/A"
        
        retirada_encontrada = None
        tipo_matching = "apenas_entrega"
        
        if contrato_entrega and contrato_entrega != "nan":
            chave_contrato = (nome_entrega, contrato_entrega)
            if chave_contrato in retiradas_dict:
                for data_retirada, retirada in retiradas_dict[chave_contrato]:
                    if data_retirada > data_entrega:
                        retirada_encontrada = retirada
                        tipo_matching = "Contrato Exato"
                        matches_por_contrato += 1
                        break
        
        if retirada_encontrada is None:
            chave_nome = (nome_entrega, "")
            if chave_nome in retiradas_dict:
                for data_retirada, retirada in retiradas_dict[chave_nome]:
                    if data_retirada > data_entrega:
                        retirada_encontrada = retirada
                        tipo_matching = "Nome Apenas"
                        matches_por_nome += 1
                        break
        
        if retirada_encontrada is not None:
            data_retirada = retirada_encontrada[col_data_retiradas]
            tempo_permanencia = (data_retirada - data_entrega).days + 1
            
            if tempo_permanencia > 0:
                resultados.append({
                    'nome_entregas': nome_entrega,
                    'nome_retiradas': str(retirada_encontrada[col_nome_retiradas]).upper().strip(),
                    'similaridade': 100.0,
                    'numero_contrato': contrato_entrega,
                    'tipo_matching': tipo_matching,
                    'tempo_medio_dias': tempo_permanencia,
                    'tempo_total_dias': tempo_permanencia,
                    'duracao_contrato_dias': tempo_permanencia,
                    'quantidade_itens': 1,
                    'data_inicio_geral': data_entrega.strftime('%d/%m/%Y'),
                    'data_fim_geral': data_retirada.strftime('%d/%m/%Y'),
                    'estabelecimento_principal': estabelecimento,
                    'status': 'encerrado',
                    'categoria': 'Empresa' if is_empresa(nome_entrega) else 'Particular'
                })
        else:
            tempo_aberto = (data_fim_periodo - data_entrega).days + 1
            contratos_abertos += 1
            
            resultados.append({
                'nome_entregas': nome_entrega,
                'nome_retiradas': nome_entrega,
                'similaridade': 100.0,
                'numero_contrato': contrato_entrega,
                'tipo_matching': "apenas_entrega",
                'tempo_medio_dias': tempo_aberto,
                'tempo_total_dias': tempo_aberto,
                'duracao_contrato_dias': tempo_aberto,
                'quantidade_itens': 1,
                'data_inicio_geral': data_entrega.strftime('%d/%m/%Y'),
                'data_fim_geral': data_fim_periodo.strftime('%d/%m/%Y'),
                'estabelecimento_principal': estabelecimento,
                'status': 'ativo',
                'categoria': 'Empresa' if is_empresa(nome_entrega) else 'Particular'
            })
    
    print(f"\nResumo: Matches por contrato: {matches_por_contrato:,} | Por nome: {matches_por_nome:,} | Abertos: {contratos_abertos:,} | Total: {len(resultados):,}")
    
    empresas = [r for r in resultados if r['categoria'] == 'Empresa']
    particulares = [r for r in resultados if r['categoria'] == 'Particular']
    
    print(f"Categorização: Empresas: {len(empresas):,} ({len(empresas)/len(resultados)*100:.1f}%) | Particulares: {len(particulares):,} ({len(particulares)/len(resultados)*100:.1f}%)")
    
    return resultados


def gerar_html(resultados):
    dados_js = []
    for r in resultados:
        dados_js.append({
            'Nome (Entregas)': r['nome_entregas'],
            'Nome (Retiradas)': r['nome_retiradas'],
            'Similaridade (%)': r['similaridade'],
            'Número do Contrato': r['numero_contrato'],
            'Tipo de Matching': r['tipo_matching'],
            'Tempo Médio (dias)': r['tempo_medio_dias'],
            'Tempo Total (dias)': r['tempo_total_dias'],
            'Duração do Contrato (dias)': r['duracao_contrato_dias'],
            'Quantidade de Itens': r['quantidade_itens'],
            'Data Início Geral': r['data_inicio_geral'],
            'Data Fim Geral': r['data_fim_geral'],
            'Estabelecimento Principal': r['estabelecimento_principal'],
            'Status': r['status'],
            'Categoria': r['categoria']
        })
    
    total_contratos = len(resultados)
    contratos_encerrados = len([r for r in resultados if r['status'] == 'encerrado'])
    contratos_ativos = len([r for r in resultados if r['status'] == 'ativo'])
    empresas = len([r for r in resultados if r['categoria'] == 'Empresa'])
    particulares = len([r for r in resultados if r['categoria'] == 'Particular'])
    tempo_medio_geral = sum([r['tempo_medio_dias'] for r in resultados if r['tempo_medio_dias'] > 0]) / len([r for r in resultados if r['tempo_medio_dias'] > 0]) if len([r for r in resultados if r['tempo_medio_dias'] > 0]) > 0 else 0
    
    periodos = {}
    for r in resultados:
        data_inicio = r['data_inicio_geral']
        mes_ano = data_inicio.split('/')[1] + '/' + data_inicio.split('/')[2]
        if mes_ano not in periodos:
            periodos[mes_ano] = 0
        periodos[mes_ano] += 1
    
    periodos_ordenados = sorted(periodos.items(), key=lambda x: (int(x[0].split('/')[1]), int(x[0].split('/')[0])))
    
    html_template = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Relatório de Contratos</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js@3.9.1/dist/chart.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #f8f9fa;
            color: #333;
        }}
        .container {{
            max-width: 1600px;
            margin: 0 auto;
            padding: 20px;
        }}
        .header {{
            background: linear-gradient(135deg, #e9ecef 0%, #f8f9fa 100%);
            color: #2c3e50;
            padding: 30px;
            text-align: center;
            margin-bottom: 30px;
            border-radius: 15px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        .section {{
            background: white;
            padding: 30px;
            margin-bottom: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }}
        .section h2 {{
            color: #2c3e50;
            margin-bottom: 25px;
            font-size: 1.8em;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        .filters {{
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 30px;
        }}
        .filter-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 20px;
            margin-bottom: 20px;
        }}
        .filter-group {{
            flex: 1;
            min-width: 200px;
        }}
        .filter-group label {{
            display: block;
            font-weight: 600;
            margin-bottom: 8px;
            color: #2c3e50;
        }}
        .filter-group select, .filter-group input {{
            width: 100%;
            padding: 12px;
            border: 2px solid #e0e6ed;
            border-radius: 8px;
            font-size: 14px;
        }}
        .btn {{
            background: #3498db;
            color: white;
            padding: 12px 25px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            margin: 5px;
        }}
        .btn:hover {{
            background: #2980b9;
        }}
        .btn-success {{
            background: #27ae60;
        }}
        .btn-success:hover {{
            background: #229954;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 25px;
            margin-bottom: 30px;
        }}
        .stat-card {{
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            text-align: center;
        }}
        .stat-value {{
            font-size: 2.5em;
            font-weight: 700;
            color: #2c3e50;
        }}
        .chart-container {{
            position: relative;
            height: 450px;
            margin: 30px 0;
            background: white;
            border-radius: 15px;
            padding: 20px;
        }}
        .chart-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
            gap: 30px;
        }}
        .final-box {{
            background: #e8f4fd;
            border: 1px solid #3498db;
            padding: 20px;
            border-radius: 15px;
            margin-bottom: 30px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Relatório de Contratos</h1>
            <p>Análise de Home Cares vs Particulares</p>
            <p>Gerado em: {data_geracao}</p>
            <p style="margin-top: 15px;"><a href="../index.html" style="color: #3498db; text-decoration: none; font-weight: 600; padding: 8px 20px; background: white; border-radius: 20px; display: inline-block;">← Voltar para Página Inicial</a></p>
        </div>
        <div class="final-box">
            <h3>Resumo Executivo</h3>
            <p><strong>Total:</strong> {total_contratos:,}</p>
            <p><strong>Empresas:</strong> {empresas:,} ({perc_empresas:.1f}%)</p>
            <p><strong>Particulares:</strong> {particulares:,} ({perc_particulares:.1f}%)</p>
            <p><strong>Encerrados:</strong> {contratos_encerrados:,} ({perc_encerrados:.1f}%)</p>
            <p><strong>Ativos:</strong> {contratos_ativos:,} ({perc_ativos:.1f}%)</p>
            <p><strong>Tempo médio:</strong> {tempo_medio_geral:.1f} dias</p>
        </div>
        <div class="section">
            <h2>Filtros</h2>
            <div class="filters">
                <div class="filter-row">
                    <div class="filter-group">
                        <label>Status:</label>
                        <select id="statusFilter">
                            <option value="">Todos</option>
                            <option value="Encerrado">Encerrados</option>
                            <option value="Ativo">Ativos</option>
                        </select>
                    </div>
                    <div class="filter-group">
                        <label>Categoria:</label>
                        <select id="categoriaFilter">
                            <option value="">Todas</option>
                            <option value="Empresa">Empresas</option>
                            <option value="Particular">Particulares</option>
                        </select>
                    </div>
                    <div class="filter-group">
                        <label>Mês Inicial:</label>
                        <select id="mesInicialFilter">
                            <option value="">Selecione</option>
                            {opcoes_mes_inicial}
                        </select>
                    </div>
                    <div class="filter-group">
                        <label>Mês Final:</label>
                        <select id="mesFinalFilter">
                            <option value="">Selecione</option>
                            {opcoes_mes_final}
                        </select>
                    </div>
                </div>
                <div class="filter-row">
                    <div class="filter-group">
                        <label>Estabelecimento:</label>
                        <select id="estabelecimentoFilter">
                            <option value="">Todos</option>
                        </select>
                    </div>
                    <div class="filter-group">
                        <label>Tempo Mínimo (dias):</label>
                        <input type="number" id="tempoMinFilter" placeholder="Ex: 10">
                    </div>
                    <div class="filter-group">
                        <label>Tempo Máximo (dias):</label>
                        <input type="number" id="tempoMaxFilter" placeholder="Ex: 100">
                    </div>
                </div>
                <div style="text-align: center;">
                    <button class="btn" onclick="aplicarFiltros()">Aplicar Filtros</button>
                    <button class="btn btn-success" onclick="limparFiltros()">Limpar</button>
                </div>
            </div>
        </div>
        <div class="section">
            <h2>Estatísticas</h2>
            <div class="stats">
                <div class="stat-card">
                    <h3>Total</h3>
                    <p class="stat-value" id="totalContratos">{total_contratos:,}</p>
                </div>
                <div class="stat-card">
                    <h3>Empresas</h3>
                    <p class="stat-value" id="totalEmpresas">{empresas:,}</p>
                </div>
                <div class="stat-card">
                    <h3>Particulares</h3>
                    <p class="stat-value" id="totalParticulares">{particulares:,}</p>
                </div>
                <div class="stat-card">
                    <h3>Encerrados</h3>
                    <p class="stat-value" id="contratosEncerrados">{contratos_encerrados:,}</p>
                </div>
                <div class="stat-card">
                    <h3>Ativos</h3>
                    <p class="stat-value" id="contratosAtivos">{contratos_ativos:,}</p>
                </div>
                <div class="stat-card">
                    <h3>Tempo Médio</h3>
                    <p class="stat-value" id="mediaDias">{tempo_medio_geral:.1f}</p>
                </div>
            </div>
        </div>
        <div class="section">
            <h2>Gráficos</h2>
            <div class="chart-grid">
                <div class="chart-container">
                    <h3>Status</h3>
                    <canvas id="statusChart"></canvas>
                </div>
                <div class="chart-container">
                    <h3>Empresas vs Particulares</h3>
                    <canvas id="categoriaChart"></canvas>
                </div>
                <div class="chart-container">
                    <h3>Por Período</h3>
                    <canvas id="periodoChart"></canvas>
                </div>
                <div class="chart-container">
                    <h3>Tempo Médio por Categoria</h3>
                    <canvas id="tempoCategoriaChart"></canvas>
                </div>
            </div>
        </div>
    </div>
    <script>
        const chartData = {dados_json};
        let dadosFiltrados = [...chartData];
        function inicializarGraficos() {{
            criarGraficoStatus();
            criarGraficoCategoria();
            criarGraficoPeriodo();
            criarGraficoTempoCategoria();
        }}
        function criarGraficoStatus() {{
            const ctx = document.getElementById('statusChart').getContext('2d');
            new Chart(ctx, {{
                type: 'doughnut',
                data: {{
                    labels: ['Encerrados', 'Ativos'],
                    datasets: [{{
                        data: [
                            dadosFiltrados.filter(r => r.Status === 'encerrado').length,
                            dadosFiltrados.filter(r => r.Status === 'ativo').length
                        ],
                        backgroundColor: ['#e74c3c', '#27ae60']
                    }}]
                }},
                options: {{ responsive: true, maintainAspectRatio: false }}
            }});
        }}
        function criarGraficoCategoria() {{
            const empresas = dadosFiltrados.filter(r => r.Categoria === 'Empresa');
            const particulares = dadosFiltrados.filter(r => r.Categoria === 'Particular');
            const ctx = document.getElementById('categoriaChart').getContext('2d');
            new Chart(ctx, {{
                type: 'doughnut',
                data: {{
                    labels: ['Empresas', 'Particulares'],
                    datasets: [{{
                        data: [empresas.length, particulares.length],
                        backgroundColor: ['#3498db', '#e74c3c']
                    }}]
                }},
                options: {{ responsive: true, maintainAspectRatio: false }}
            }});
        }}
        function criarGraficoPeriodo() {{
            const periodos = {{}};
            dadosFiltrados.forEach(row => {{
                const mesAno = row['Data Início Geral'].split('/')[1] + '/' + row['Data Início Geral'].split('/')[2];
                periodos[mesAno] = (periodos[mesAno] || 0) + 1;
            }});
            const periodosOrdenados = Object.entries(periodos).sort((a, b) => {{
                const [mesA, anoA] = a[0].split('/');
                const [mesB, anoB] = b[0].split('/');
                return anoA - anoB || mesA - mesB;
            }});
            const ctx = document.getElementById('periodoChart').getContext('2d');
            new Chart(ctx, {{
                type: 'bar',
                data: {{
                    labels: periodosOrdenados.map(p => p[0]),
                    datasets: [{{
                        label: 'Contratos',
                        data: periodosOrdenados.map(p => p[1]),
                        backgroundColor: 'rgba(52, 152, 219, 0.8)'
                    }}]
                }},
                options: {{ responsive: true, maintainAspectRatio: false, scales: {{ y: {{ beginAtZero: true }} }} }}
            }});
        }}
        function criarGraficoTempoCategoria() {{
            const empresas = dadosFiltrados.filter(r => r.Categoria === 'Empresa');
            const particulares = dadosFiltrados.filter(r => r.Categoria === 'Particular');
            const tempoEmpresas = empresas.length > 0 ? empresas.reduce((s, r) => s + r['Tempo Médio (dias)'], 0) / empresas.length : 0;
            const tempoParticulares = particulares.length > 0 ? particulares.reduce((s, r) => s + r['Tempo Médio (dias)'], 0) / particulares.length : 0;
            const ctx = document.getElementById('tempoCategoriaChart').getContext('2d');
            new Chart(ctx, {{
                type: 'bar',
                data: {{
                    labels: ['Empresas', 'Particulares'],
                    datasets: [{{
                        label: 'Tempo Médio (dias)',
                        data: [tempoEmpresas.toFixed(1), tempoParticulares.toFixed(1)],
                        backgroundColor: ['rgba(52, 152, 219, 0.8)', 'rgba(231, 76, 60, 0.8)']
                    }}]
                }},
                options: {{ responsive: true, maintainAspectRatio: false, scales: {{ y: {{ beginAtZero: true }} }} }}
            }});
        }}
        function aplicarFiltros() {{
            const status = document.getElementById('statusFilter').value;
            const categoria = document.getElementById('categoriaFilter').value;
            const mesInicial = document.getElementById('mesInicialFilter').value;
            const mesFinal = document.getElementById('mesFinalFilter').value;
            const estabelecimento = document.getElementById('estabelecimentoFilter').value;
            const tempoMin = document.getElementById('tempoMinFilter').value;
            const tempoMax = document.getElementById('tempoMaxFilter').value;
            dadosFiltrados = chartData.filter(row => {{
                if (status && ((status === 'Encerrado' && row.Status !== 'encerrado') || (status === 'Ativo' && row.Status !== 'ativo'))) return false;
                if (categoria && ((categoria === 'Empresa' && row.Categoria !== 'Empresa') || (categoria === 'Particular' && row.Categoria !== 'Particular'))) return false;
                if (mesInicial || mesFinal) {{
                    const mesAno = row['Data Início Geral'].split('/')[1] + '/' + row['Data Início Geral'].split('/')[2];
                    const [mes, ano] = mesAno.split('/');
                    const periodoNumero = parseInt(ano) * 100 + parseInt(mes);
                    if (mesInicial) {{
                        const [mesIni, anoIni] = mesInicial.split('/');
                        if (periodoNumero < parseInt(anoIni) * 100 + parseInt(mesIni)) return false;
                    }}
                    if (mesFinal) {{
                        const [mesFim, anoFim] = mesFinal.split('/');
                        if (periodoNumero > parseInt(anoFim) * 100 + parseInt(mesFim)) return false;
                    }}
                }}
                if (estabelecimento && row['Estabelecimento Principal'] !== estabelecimento) return false;
                if (tempoMin && parseFloat(row['Tempo Médio (dias)']) < parseFloat(tempoMin)) return false;
                if (tempoMax && parseFloat(row['Tempo Médio (dias)']) > parseFloat(tempoMax)) return false;
                return true;
            }});
            atualizarEstatisticas();
            atualizarGraficos();
        }}
        function limparFiltros() {{
            document.getElementById('statusFilter').value = '';
            document.getElementById('categoriaFilter').value = '';
            document.getElementById('mesInicialFilter').value = '';
            document.getElementById('mesFinalFilter').value = '';
            document.getElementById('estabelecimentoFilter').value = '';
            document.getElementById('tempoMinFilter').value = '';
            document.getElementById('tempoMaxFilter').value = '';
            dadosFiltrados = [...chartData];
            atualizarEstatisticas();
            atualizarGraficos();
        }}
        function atualizarEstatisticas() {{
            const total = dadosFiltrados.length;
            const encerrados = dadosFiltrados.filter(r => r.Status === 'encerrado').length;
            const ativos = dadosFiltrados.filter(r => r.Status === 'ativo').length;
            const empresas = dadosFiltrados.filter(r => r.Categoria === 'Empresa').length;
            const particulares = dadosFiltrados.filter(r => r.Categoria === 'Particular').length;
            const temposValidos = dadosFiltrados.filter(r => r['Tempo Médio (dias)'] > 0);
            const mediaDias = temposValidos.length > 0 ? (temposValidos.reduce((s, r) => s + r['Tempo Médio (dias)'], 0) / temposValidos.length).toFixed(1) : 0;
            document.getElementById('totalContratos').textContent = total.toLocaleString();
            document.getElementById('totalEmpresas').textContent = empresas.toLocaleString();
            document.getElementById('totalParticulares').textContent = particulares.toLocaleString();
            document.getElementById('contratosEncerrados').textContent = encerrados.toLocaleString();
            document.getElementById('contratosAtivos').textContent = ativos.toLocaleString();
            document.getElementById('mediaDias').textContent = mediaDias;
        }}
        function atualizarGraficos() {{
            Chart.helpers.each(Chart.instances, function(instance) {{ instance.destroy(); }});
            criarGraficoStatus();
            criarGraficoCategoria();
            criarGraficoPeriodo();
            criarGraficoTempoCategoria();
        }}
        function popularFiltros() {{
            const estabelecimentos = [...new Set(chartData.map(r => r['Estabelecimento Principal']).filter(e => e))];
            const select = document.getElementById('estabelecimentoFilter');
            estabelecimentos.forEach(estab => {{
                const option = document.createElement('option');
                option.value = estab;
                option.textContent = estab;
                select.appendChild(option);
            }});
        }}
        window.onload = function() {{
            popularFiltros();
            inicializarGraficos();
        }};
    </script>
</body>
</html>"""
    
    opcoes_mes_inicial = '\n'.join([f'<option value="{periodo}">{periodo} ({count:,})</option>' for periodo, count in periodos_ordenados])
    opcoes_mes_final = '\n'.join([f'<option value="{periodo}">{periodo} ({count:,})</option>' for periodo, count in periodos_ordenados])
    
    html_content = html_template.format(
        data_geracao=datetime.now().strftime('%d/%m/%Y às %H:%M'),
        total_contratos=total_contratos,
        empresas=empresas,
        particulares=particulares,
        perc_empresas=empresas/total_contratos*100 if total_contratos > 0 else 0,
        perc_particulares=particulares/total_contratos*100 if total_contratos > 0 else 0,
        contratos_encerrados=contratos_encerrados,
        contratos_ativos=contratos_ativos,
        perc_encerrados=contratos_encerrados/total_contratos*100 if total_contratos > 0 else 0,
        perc_ativos=contratos_ativos/total_contratos*100 if total_contratos > 0 else 0,
        tempo_medio_geral=tempo_medio_geral,
        opcoes_mes_inicial=opcoes_mes_inicial,
        opcoes_mes_final=opcoes_mes_final,
        dados_json=json.dumps(dados_js, ensure_ascii=False, indent=2)
    )
    
    return html_content


def main():
    print("=" * 60)
    print("GERADOR DE RELATÓRIO DE CONTRATOS")
    print("=" * 60)
    
    entregas_df, retiradas_df = carregar_todos_arquivos()
    
    if entregas_df is None or retiradas_df is None:
        print("\nERRO: Não foi possível carregar os dados")
        print("Verifique se as pastas 'data/entregas' e 'data/retiradas' existem")
        return
    
    resultados = calcular_tempo_medio_contratos(entregas_df, retiradas_df)
    html_content = gerar_html(resultados)
    
    os.makedirs("output", exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"output/relatorio_{timestamp}.html"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"\n{'=' * 60}")
    print(f"Relatório gerado: {filename}")
    print(f"Total de contratos: {len(resultados):,}")
    print(f"{'=' * 60}")
    print(f"\n📄 Página Inicial: index.html")
    print(f"📊 Relatório: {filename}")
    print(f"\n💡 Dica: Abra o index.html no navegador para acessar todos os relatórios!")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
