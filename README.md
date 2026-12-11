# Análise de pedidos de back office

Projeto de estudo que analisa pedidos de conexão nova para entender **reprovações e prazos**.

> Todos os dados são **fictícios**, gerados por código. Não há informações de empresas ou clientes reais, e os resultados são apenas ilustrativos.

## Perguntas e respostas

| Pergunta | Resultado na base fictícia |
|---|---|
| Quem tem mais reprovação? | PJ (31,8%), contra PF (19,6%) |
| Qual o motivo mais comum? | Comprovante de posse do imóvel (49 casos) |
| Quanto tempo leva a análise? | PF: 2,6 dias em média; PJ: 4,5 dias |

![Reprovação por tipo de cliente](grafico_reprovacao.png)
![Motivos de reprovação](grafico_motivos.png)
![Prazo médio](grafico_prazo.png)

## Tecnologias

Python, pandas, matplotlib e SQL.

## Arquivos

- `gerar_dados.py`: cria a base fictícia (`pedidos.csv`)
- `analise.py`: calcula os indicadores e gera os gráficos
- `consultas.sql`: as mesmas perguntas respondidas em SQL

## Como executar

```bash
pip install -r requirements.txt
python gerar_dados.py
python analise.py
```
