# Análise de Finanças Pessoais

Dataset utilizado: 
- [Financial Transactions Dataset (Expenses & Income)
](https://www.kaggle.com/datasets/artemkabseu/financial-transactions-dataset-expenses-and-income?resource=download)

## Problema
Entender padrões de gastos e receitas ao longo do tempo para apoiar decisões financeiras mais conscientes.

## Solução
Desenvolvimento de um pipeline em Python com Pandas para tratamento de dados, consolidação de receitas e despesas, e geração de visualizações para análise dos resultados.

## Ferramentas
- Python
- Pandas
- Power BI / Matplotlib

## Resultados
- Identificação das categorias com maior gasto.
- Identificação de meses com saldo negativo.
- Análise de padrão de consumo ao longo do período.

### Saldo por mês
![Saldo por mês](images/BalancePerMonth.png)

Análise:
- O mês 3 apresenta o menor saldo do período, indicando possível desequilíbrio entre receitas e despesas. Esse comportamento sugere necessidade de ajuste nos gastos ou aumento de receita nesse intervalo.
- O maior saldo ocorre no mês 9, representando o melhor desempenho no período analisado.
- A evolução mensal mostra oscilação relevante, com recuperação após o mês 4 e queda no fechamento do período.

### Receitas vs Despesas por categoria
![Receitas e despesas por categoria](images/incomeExpensesPerCategory.png)

Análise:
- As despesas estão concentradas principalmente nas categorias Loan given e Other, indicando baixa diversificação de gastos. Isso sugere que intervenções nessas categorias podem gerar maior impacto na redução total de despesas.
- As maiores receitas aparecem em Second Work e job, que sustentam os picos positivos de saldo.
- O padrão por categoria indica concentração de gastos em poucos grupos, o que facilita priorizar ações de redução de custo.

### Insights de Negócio

- Existe concentração de despesas em poucas categorias, o que facilita ações diretas de redução de custo.
- A variação mensal do saldo indica falta de estabilidade financeira ao longo do período.
- A dependência de poucas fontes de receita (ex: Second Work e Job) pode representar risco caso haja queda nessas entradas.

