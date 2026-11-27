import requests
import pandas as pd
import json
import time

# ==================================================================
# PARTE 1: CONFIGURAÇÕES QUE VOCÊ DEVE PREENCHER (APENAS ISSO!)
# ==================================================================

# URL da requisição (copie exatamente da aba Network)
url = "https://wabi-brazil-south-api.analysis.windows.net/public/reports/querydata?synchronous=true"

# CABEÇALHOS (Headers) - Copie da aba Network ou do conversor cURL.
# Abaixo está um exemplo com placeholders. Substitua pelos SEUS valores.
headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
    'ActivityId': 'bd6b8e52-9f68-46af-8db1-1cb954b674e8',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json;charset=UTF-8',
    'Origin': 'https://app.powerbi.com',
    'Referer': 'https://app.powerbi.com/',
    'RequestId': '5d2c465f-6ca3-30cf-3025-678ce760e382',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'cross-site',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
    'X-PowerBI-ResourceKey': '69305b85-0330-4f29-9890-0ea81e40c7d3',
    'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
}

# PAYLOAD (Corpo da Requisição) - Este é o JSON que o navegador envia.
# Você pode copiar o payload inteiro da aba Network (aba "Payload" ou "Request").
# Aqui vai um exemplo de estrutura. Cole o SEU payload completo.
payload = {
    "version": "1.0.0",
    "queries": [
        {
            "Query": {
                "Commands": [
                    {
                        "SemanticQueryDataShapeCommand": {
                            "Query": {
                                "Version": 2,
                                "From": [
                                    {
                                        "Name": "q",
                                        "Expression": {
                                            "Subquery": {
                                                "Query": {
                                                    "Version": 2,
                                                    "From": [
                                                        {
                                                            "Name": "f",
                                                            "Entity": "FT-Ocupacao",
                                                            "Type": 0
                                                        }
                                                    ],
                                                    "Select": [
                                                        {
                                                            "Column": {
                                                                "Expression": {
                                                                    "SourceRef": {
                                                                        "Source": "f"
                                                                    }
                                                                },
                                                                "Property": "Nome da ocupação"
                                                            },
                                                            "Name": "FT-Ocupacao.Nome da ocupação"
                                                        }
                                                    ],
                                                    "Where": [
                                                        {
                                                            "Condition": {
                                                                "In": {
                                                                    "Expressions": [
                                                                        {
                                                                            "Column": {
                                                                                "Expression": {
                                                                                    "SourceRef": {
                                                                                        "Source": "f"
                                                                                    }
                                                                                },
                                                                                "Property": "Ocupação - Pesquisa"
                                                                            }
                                                                        }
                                                                    ],
                                                                    "Values": [
                                                                        [
                                                                            {
                                                                                "Literal": {
                                                                                    "Value": "'212405 - Analista De Desenvolvimento De Sistemas'"
                                                                                }
                                                                            }
                                                                        ]
                                                                    ]
                                                                }
                                                            }
                                                        },
                                                        {
                                                            "Condition": {
                                                                "Comparison": {
                                                                    "ComparisonKind": 2,
                                                                    "Left": {
                                                                        "Column": {
                                                                            "Expression": {
                                                                                "SourceRef": {
                                                                                    "Source": "f"
                                                                                }
                                                                            },
                                                                            "Property": "cdg_cbo"
                                                                        }
                                                                    },
                                                                    "Right": {
                                                                        "Literal": {
                                                                            "Value": "111325L"
                                                                        }
                                                                    }
                                                                }
                                                            }
                                                        }
                                                    ],
                                                    "OrderBy": [
                                                        {
                                                            "Direction": 1,
                                                            "Expression": {
                                                                "Column": {
                                                                    "Expression": {
                                                                        "SourceRef": {
                                                                            "Source": "f"
                                                                        }
                                                                    },
                                                                    "Property": "Nome da ocupação"
                                                                }
                                                            }
                                                        }
                                                    ]
                                                }
                                            }
                                        },
                                        "Type": 2
                                    },
                                    {
                                        "Name": "q1",
                                        "Expression": {
                                            "Subquery": {
                                                "Query": {
                                                    "Version": 2,
                                                    "From": [
                                                        {
                                                            "Name": "f1",
                                                            "Entity": "FT-Ocupacao",
                                                            "Type": 0
                                                        }
                                                    ],
                                                    "Select": [
                                                        {
                                                            "Aggregation": {
                                                                "Expression": {
                                                                    "Column": {
                                                                        "Expression": {
                                                                            "SourceRef": {
                                                                                "Source": "f1"
                                                                            }
                                                                        },
                                                                        "Property": "Remuneração Média"
                                                                    }
                                                                },
                                                                "Function": 0
                                                            },
                                                            "Name": "Sum(FT-Ocupacao.Remuneração Média)"
                                                        }
                                                    ],
                                                    "Where": [
                                                        {
                                                            "Condition": {
                                                                "In": {
                                                                    "Expressions": [
                                                                        {
                                                                            "Column": {
                                                                                "Expression": {
                                                                                    "SourceRef": {
                                                                                        "Source": "f1"
                                                                                    }
                                                                                },
                                                                                "Property": "Ocupação - Pesquisa"
                                                                            }
                                                                        }
                                                                    ],
                                                                    "Values": [
                                                                        [
                                                                            {
                                                                                "Literal": {
                                                                                    "Value": "'212405 - Analista De Desenvolvimento De Sistemas'"
                                                                                }
                                                                            }
                                                                        ]
                                                                    ]
                                                                }
                                                            }
                                                        },
                                                        {
                                                            "Condition": {
                                                                "Comparison": {
                                                                    "ComparisonKind": 2,
                                                                    "Left": {
                                                                        "Column": {
                                                                            "Expression": {
                                                                                "SourceRef": {
                                                                                    "Source": "f1"
                                                                                }
                                                                            },
                                                                            "Property": "cdg_cbo"
                                                                        }
                                                                    },
                                                                    "Right": {
                                                                        "Literal": {
                                                                            "Value": "111325L"
                                                                        }
                                                                    }
                                                                }
                                                            }
                                                        }
                                                    ]
                                                }
                                            }
                                        },
                                        "Type": 2
                                    },
                                    {
                                        "Name": "q2",
                                        "Expression": {
                                            "Subquery": {
                                                "Query": {
                                                    "Version": 2,
                                                    "From": [
                                                        {
                                                            "Name": "f2",
                                                            "Entity": "FT-Ocupacao",
                                                            "Type": 0
                                                        }
                                                    ],
                                                    "Select": [
                                                        {
                                                            "Column": {
                                                                "Expression": {
                                                                    "SourceRef": {
                                                                        "Source": "f2"
                                                                    }
                                                                },
                                                                "Property": "Família ocupacional"
                                                            },
                                                            "Name": "FT-Ocupacao.Família ocupacional"
                                                        }
                                                    ],
                                                    "Where": [
                                                        {
                                                            "Condition": {
                                                                "In": {
                                                                    "Expressions": [
                                                                        {
                                                                            "Column": {
                                                                                "Expression": {
                                                                                    "SourceRef": {
                                                                                        "Source": "f2"
                                                                                    }
                                                                                },
                                                                                "Property": "Ocupação - Pesquisa"
                                                                            }
                                                                        }
                                                                    ],
                                                                    "Values": [
                                                                        [
                                                                            {
                                                                                "Literal": {
                                                                                    "Value": "'212405 - Analista De Desenvolvimento De Sistemas'"
                                                                                }
                                                                            }
                                                                        ]
                                                                    ]
                                                                }
                                                            }
                                                        },
                                                        {
                                                            "Condition": {
                                                                "Comparison": {
                                                                    "ComparisonKind": 2,
                                                                    "Left": {
                                                                        "Column": {
                                                                            "Expression": {
                                                                                "SourceRef": {
                                                                                    "Source": "f2"
                                                                                }
                                                                            },
                                                                            "Property": "cdg_cbo"
                                                                        }
                                                                    },
                                                                    "Right": {
                                                                        "Literal": {
                                                                            "Value": "111325L"
                                                                        }
                                                                    }
                                                                }
                                                            }
                                                        }
                                                    ],
                                                    "OrderBy": [
                                                        {
                                                            "Direction": 1,
                                                            "Expression": {
                                                                "Column": {
                                                                    "Expression": {
                                                                        "SourceRef": {
                                                                            "Source": "f2"
                                                                        }
                                                                    },
                                                                    "Property": "Família ocupacional"
                                                                }
                                                            }
                                                        }
                                                    ]
                                                }
                                            }
                                        },
                                        "Type": 2
                                    },
                                    {
                                        "Name": "q3",
                                        "Expression": {
                                            "Subquery": {
                                                "Query": {
                                                    "Version": 2,
                                                    "From": [
                                                        {
                                                            "Name": "f3",
                                                            "Entity": "FT-Ocupacao",
                                                            "Type": 0
                                                        }
                                                    ],
                                                    "Select": [
                                                        {
                                                            "Aggregation": {
                                                                "Expression": {
                                                                    "Column": {
                                                                        "Expression": {
                                                                            "SourceRef": {
                                                                                "Source": "f3"
                                                                            }
                                                                        },
                                                                        "Property": "Quantidade de Vínculos"
                                                                    }
                                                                },
                                                                "Function": 0
                                                            },
                                                            "Name": "Sum(FT-Ocupacao.Quantidade de Vínculos)"
                                                        }
                                                    ],
                                                    "Where": [
                                                        {
                                                            "Condition": {
                                                                "In": {
                                                                    "Expressions": [
                                                                        {
                                                                            "Column": {
                                                                                "Expression": {
                                                                                    "SourceRef": {
                                                                                        "Source": "f3"
                                                                                    }
                                                                                },
                                                                                "Property": "Ocupação - Pesquisa"
                                                                            }
                                                                        }
                                                                    ],
                                                                    "Values": [
                                                                        [
                                                                            {
                                                                                "Literal": {
                                                                                    "Value": "'212405 - Analista De Desenvolvimento De Sistemas'"
                                                                                }
                                                                            }
                                                                        ]
                                                                    ]
                                                                }
                                                            }
                                                        },
                                                        {
                                                            "Condition": {
                                                                "Comparison": {
                                                                    "ComparisonKind": 2,
                                                                    "Left": {
                                                                        "Column": {
                                                                            "Expression": {
                                                                                "SourceRef": {
                                                                                    "Source": "f3"
                                                                                }
                                                                            },
                                                                            "Property": "cdg_cbo"
                                                                        }
                                                                    },
                                                                    "Right": {
                                                                        "Literal": {
                                                                            "Value": "111325L"
                                                                        }
                                                                    }
                                                                }
                                                            }
                                                        }
                                                    ]
                                                }
                                            }
                                        },
                                        "Type": 2
                                    }
                                ],
                                "Select": [
                                    {
                                        "Aggregation": {
                                            "Expression": {
                                                "Column": {
                                                    "Expression": {
                                                        "SourceRef": {
                                                            "Source": "q"
                                                        }
                                                    },
                                                    "Property": "FT-Ocupacao.Nome da ocupação"
                                                }
                                            },
                                            "Function": 3
                                        },
                                        "Name": "Min(expr.FT-Ocupacao.Nome da ocupação)"
                                    },
                                    {
                                        "Aggregation": {
                                            "Expression": {
                                                "Column": {
                                                    "Expression": {
                                                        "SourceRef": {
                                                            "Source": "q1"
                                                        }
                                                    },
                                                    "Property": "Sum(FT-Ocupacao.Remuneração Média)"
                                                }
                                            },
                                            "Function": 3
                                        },
                                        "Name": "Min(expr.Sum(FT-Ocupacao.Remuneração Média))"
                                    },
                                    {
                                        "Aggregation": {
                                            "Expression": {
                                                "Column": {
                                                    "Expression": {
                                                        "SourceRef": {
                                                            "Source": "q2"
                                                        }
                                                    },
                                                    "Property": "FT-Ocupacao.Família ocupacional"
                                                }
                                            },
                                            "Function": 3
                                        },
                                        "Name": "Min(expr.FT-Ocupacao.Família ocupacional)"
                                    },
                                    {
                                        "Aggregation": {
                                            "Expression": {
                                                "Column": {
                                                    "Expression": {
                                                        "SourceRef": {
                                                            "Source": "q3"
                                                        }
                                                    },
                                                    "Property": "Sum(FT-Ocupacao.Quantidade de Vínculos)"
                                                }
                                            },
                                            "Function": 3
                                        },
                                        "Name": "Min(expr.Sum(FT-Ocupacao.Quantidade de Vínculos))"
                                    }
                                ]
                            },
                            "Binding": {
                                "Primary": {
                                    "Groupings": [
                                        {
                                            "Projections": [
                                                0,
                                                1,
                                                2,
                                                3
                                            ]
                                        }
                                    ]
                                },
                                "Version": 1
                            },
                            "ExecutionMetricsKind": 1
                        }
                    }
                ]
            },
            "CacheKey": "{\"Commands\":[{\"SemanticQueryDataShapeCommand\":{\"Query\":{\"Version\":2,\"From\":[{\"Name\":\"q\",\"Expression\":{\"Subquery\":{\"Query\":{\"Version\":2,\"From\":[{\"Name\":\"f\",\"Entity\":\"FT-Ocupacao\",\"Type\":0}],\"Select\":[{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f\"}},\"Property\":\"Nome da ocupação\"},\"Name\":\"FT-Ocupacao.Nome da ocupação\"}],\"Where\":[{\"Condition\":{\"In\":{\"Expressions\":[{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f\"}},\"Property\":\"Ocupação - Pesquisa\"}}],\"Values\":[[{\"Literal\":{\"Value\":\"'212405 - Analista De Desenvolvimento De Sistemas'\"}}]]}}},{\"Condition\":{\"Comparison\":{\"ComparisonKind\":2,\"Left\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f\"}},\"Property\":\"cdg_cbo\"}},\"Right\":{\"Literal\":{\"Value\":\"111325L\"}}}}}],\"OrderBy\":[{\"Direction\":1,\"Expression\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f\"}},\"Property\":\"Nome da ocupação\"}}}]}}},\"Type\":2},{\"Name\":\"q1\",\"Expression\":{\"Subquery\":{\"Query\":{\"Version\":2,\"From\":[{\"Name\":\"f1\",\"Entity\":\"FT-Ocupacao\",\"Type\":0}],\"Select\":[{\"Aggregation\":{\"Expression\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f1\"}},\"Property\":\"Remuneração Média\"}},\"Function\":0},\"Name\":\"Sum(FT-Ocupacao.Remuneração Média)\"}],\"Where\":[{\"Condition\":{\"In\":{\"Expressions\":[{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f1\"}},\"Property\":\"Ocupação - Pesquisa\"}}],\"Values\":[[{\"Literal\":{\"Value\":\"'212405 - Analista De Desenvolvimento De Sistemas'\"}}]]}}},{\"Condition\":{\"Comparison\":{\"ComparisonKind\":2,\"Left\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f1\"}},\"Property\":\"cdg_cbo\"}},\"Right\":{\"Literal\":{\"Value\":\"111325L\"}}}}}]}}},\"Type\":2},{\"Name\":\"q2\",\"Expression\":{\"Subquery\":{\"Query\":{\"Version\":2,\"From\":[{\"Name\":\"f2\",\"Entity\":\"FT-Ocupacao\",\"Type\":0}],\"Select\":[{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f2\"}},\"Property\":\"Família ocupacional\"},\"Name\":\"FT-Ocupacao.Família ocupacional\"}],\"Where\":[{\"Condition\":{\"In\":{\"Expressions\":[{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f2\"}},\"Property\":\"Ocupação - Pesquisa\"}}],\"Values\":[[{\"Literal\":{\"Value\":\"'212405 - Analista De Desenvolvimento De Sistemas'\"}}]]}}},{\"Condition\":{\"Comparison\":{\"ComparisonKind\":2,\"Left\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f2\"}},\"Property\":\"cdg_cbo\"}},\"Right\":{\"Literal\":{\"Value\":\"111325L\"}}}}}],\"OrderBy\":[{\"Direction\":1,\"Expression\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f2\"}},\"Property\":\"Família ocupacional\"}}}]}}},\"Type\":2},{\"Name\":\"q3\",\"Expression\":{\"Subquery\":{\"Query\":{\"Version\":2,\"From\":[{\"Name\":\"f3\",\"Entity\":\"FT-Ocupacao\",\"Type\":0}],\"Select\":[{\"Aggregation\":{\"Expression\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f3\"}},\"Property\":\"Quantidade de Vínculos\"}},\"Function\":0},\"Name\":\"Sum(FT-Ocupacao.Quantidade de Vínculos)\"}],\"Where\":[{\"Condition\":{\"In\":{\"Expressions\":[{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f3\"}},\"Property\":\"Ocupação - Pesquisa\"}}],\"Values\":[[{\"Literal\":{\"Value\":\"'212405 - Analista De Desenvolvimento De Sistemas'\"}}]]}}},{\"Condition\":{\"Comparison\":{\"ComparisonKind\":2,\"Left\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"f3\"}},\"Property\":\"cdg_cbo\"}},\"Right\":{\"Literal\":{\"Value\":\"111325L\"}}}}}]}}},\"Type\":2}],\"Select\":[{\"Aggregation\":{\"Expression\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"q\"}},\"Property\":\"FT-Ocupacao.Nome da ocupação\"}},\"Function\":3},\"Name\":\"Min(expr.FT-Ocupacao.Nome da ocupação)\"},{\"Aggregation\":{\"Expression\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"q1\"}},\"Property\":\"Sum(FT-Ocupacao.Remuneração Média)\"}},\"Function\":3},\"Name\":\"Min(expr.Sum(FT-Ocupacao.Remuneração Média))\"},{\"Aggregation\":{\"Expression\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"q2\"}},\"Property\":\"FT-Ocupacao.Família ocupacional\"}},\"Function\":3},\"Name\":\"Min(expr.FT-Ocupacao.Família ocupacional)\"},{\"Aggregation\":{\"Expression\":{\"Column\":{\"Expression\":{\"SourceRef\":{\"Source\":\"q3\"}},\"Property\":\"Sum(FT-Ocupacao.Quantidade de Vínculos)\"}},\"Function\":3},\"Name\":\"Min(expr.Sum(FT-Ocupacao.Quantidade de Vínculos))\"}]},\"Binding\":{\"Primary\":{\"Groupings\":[{\"Projections\":[0,1,2,3]}]},\"Version\":1},\"ExecutionMetricsKind\":1}}]}",
            "QueryId": "",
            "ApplicationContext": {
                "DatasetId": "c3e64412-e811-444b-ae80-b8763c834031",
                "Sources": [
                    {
                        "ReportId": "bbd959dc-fb46-4561-b927-583fc199920b",
                        "VisualId": "e3b78b15fc20159487df"
                    }
                ]
            }
        }
    ],
    "cancelQueries": [],
    "modelId": 9011550
}


# ==================================================================
# PARTE 2: FUNÇÕES (NÃO PRECISA ALTERAR NADA AQUI)
# ==================================================================

def extrair_dados(url, headers, payload):
    """Faz a requisição POST e retorna o JSON da resposta."""
    print("Enviando requisição para o Power BI...")
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        print("✅ Requisição bem-sucedida!")
        return response.json()
    else:
        print(f"❌ Erro {response.status_code}")
        print("Detalhes:", response.text)
        return None

def converter_para_dataframe(dados_json):
    """Converte o JSON retornado pelo Power BI em um DataFrame do pandas."""
    try:
        # Caminho típico para os dados. Pode variar, mas geralmente é isso.
        tabelas = dados_json['results'][0]['result']['data']['dsr']['DS'][0]['PH']
        dm0 = tabelas[0]['DM0']  # primeira tabela de dados

        # Extrai nomes das colunas (primeiro item do DM0)
        colunas_info = dm0[0]['S']
        nomes_colunas = []
        for col in colunas_info:
            if col['Kind'] == 1:  # coluna comum
                nomes_colunas.append(col['Value'])
            else:  # coluna de hierarquia ou medida
                nomes_colunas.append(col['GroupKeys'][0]['Source']['Property'])

        # Extrai linhas de dados (itens a partir do índice 1)
        dados = []
        for linha in dm0[1:]:
            dados.append(linha['C'])

        df = pd.DataFrame(dados, columns=nomes_colunas)
        return df
    except Exception as e:
        print("Erro ao interpretar o JSON:", e)
        # Se der erro, imprima a estrutura para você analisar
        with open("resposta_erro.json", "w", encoding="utf-8") as f:
            json.dump(dados_json, f, indent=2, ensure_ascii=False)
        print("A resposta completa foi salva em 'resposta_erro.json' para análise.")
        return None

# ==================================================================
# PARTE 3: EXECUÇÃO PRINCIPAL
# ==================================================================

if __name__ == "__main__":
    # 1. Fazer a requisição
    resposta = extrair_dados(url, headers, payload)

    if resposta:
        # 2. Converter para DataFrame
        df = converter_para_dataframe(resposta)

        if df is not None and not df.empty:
            # 3. Mostrar uma prévia e salvar
            print("\n--- Primeiras 5 linhas dos dados extraídos ---")
            print(df.head())
            nome_arquivo = "dados_guia_ocupacoes.csv"
            df.to_csv(nome_arquivo, index=False, encoding='utf-8-sig')
            print(f"\n✅ Sucesso! {len(df)} linhas salvas em '{nome_arquivo}'.")
        else:
            print("⚠️ Não foi possível extrair dados estruturados.")
    else:
        print("⚠️ A requisição falhou. Verifique os headers e o payload.")

    # Pequena pausa para não sobrecarregar o servidor
    time.sleep(2)