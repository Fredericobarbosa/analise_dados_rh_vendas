# Análise de Dados - RH e Vendas

Este projeto contém duas análises interativas construídas com Streamlit: uma para dados de RH e outra para vendas em lojas.

## Estrutura do projeto

- `rh.py` - Aplicação principal de análise estatística de RH.
- `pages/vendas.py` - Página adicional para análise exploratória de vendas (usada pelo Streamlit multipage).
- `arquivos_analise/` - Contém os arquivos Excel usados (`dados_rh_DSM_ADS.xlsx` e `vendas_loja_DSM_ADS.xlsx`).
- `ComandosAplicação.txt` - Comandos rápidos para instalar dependências e executar a aplicação.

## Tecnologias e pacotes usados

- Python 3.8+ (recomendado)
- Streamlit - UI web interativa
- pandas - manipulação de dados
- numpy - operações numéricas
- scipy - funções estatísticas (Shapiro-Wilk, skew, kurtosis)
- plotly - visualizações interativas
- openpyxl - leitura de arquivos Excel (.xlsx)

## Arquivos principais

- `rh.py` usa: `streamlit`, `pandas`, `numpy`, `plotly.express`, `scipy.stats`.
- `pages/vendas.py` usa: `streamlit`, `pandas`, `numpy`, `plotly.express`, `scipy.stats`.

## Instalação

Abra o PowerShell na pasta do projeto (`analise_dados_rh_vendas`) e execute:

```powershell
pip install -r requirements.txt
```

Se preferir instalar manualmente:

```powershell
pip install streamlit pandas numpy scipy plotly openpyxl
```

## Como rodar

No PowerShell, dentro da pasta do projeto, execute:

```powershell
streamlit run rh.py
```

- O Streamlit irá iniciar um servidor local e abrir a interface no navegador.
- Se desejar rodar a versão multipage (caso tenha `app.py` que importe as páginas), altere o comando conforme apropriado: `streamlit run app.py`.

Para parar a aplicação: pressione Ctrl+C no terminal.

## Observações e dicas

- Os scripts carregam arquivos Excel de `./arquivos_analise/`. Garanta que os arquivos `dados_rh_DSM_ADS.xlsx` e `vendas_loja_DSM_ADS.xlsx` estejam presentes nessa pasta.
- Se houver erro de leitura `.xlsx`, instale/atualize `openpyxl`.
- Para garantir que os caminhos funcionem independentemente do diretório corrente, recomenda-se ajustar os scripts para usar `pathlib.Path(__file__).parent`.

## Licença

Use conforme necessário.
