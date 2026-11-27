# INOVA WebScraping

Script de apoio ao projeto [INOVA](https://github.com/SaraCastilhos/INOVA): extrai dados do painel público do Guia de Ocupações (Power BI), como nome da ocupação, família ocupacional, remuneração média e quantidade de vínculos, e salva em CSV.

## Como usar

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python extrair_guia_ocupacoes.py
```

O resultado é salvo em `dados_guia_ocupacoes.csv`. Se a resposta do Power BI não puder ser interpretada, ela é salva em `resposta_erro.json` para análise.

## Configuração

A URL, os headers e o payload da consulta ficam no início do script (Parte 1). Para consultar outra ocupação ou atualizar a requisição, copie os valores da aba Network do navegador ao abrir o painel.
