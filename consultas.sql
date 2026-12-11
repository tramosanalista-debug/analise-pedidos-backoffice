-- As mesmas perguntas da análise, em SQL (tabela "pedidos").

-- Percentual de reprovação por tipo de cliente
SELECT tipo_cliente,
       ROUND(100.0 * SUM(status = 'Reprovado') / COUNT(*), 1) AS reprovacao_pct
FROM pedidos
GROUP BY tipo_cliente;

-- Motivos de reprovação
SELECT motivo_reprovacao, COUNT(*) AS quantidade
FROM pedidos
WHERE status = 'Reprovado'
GROUP BY motivo_reprovacao
ORDER BY quantidade DESC;

-- Prazo médio de análise
SELECT tipo_cliente, ROUND(AVG(dias_analise), 1) AS dias_medios
FROM pedidos
GROUP BY tipo_cliente;
