SELECT Region, OrderYear, SUM(Sales) AS TotalSales

FROM superstore_clean

GROUP BY Region, OrderYear

ORDER BY TotalSales DESC;

--Lucro por Categoria e Segmento

SELECT Category, Segment, ROUND(SUM(Profit),2) AS TotalProfit
FROM superstore_clean
GROUP BY Category, Segment
ORDER BY TotalProfit DESC;

--Top 10 produtos mais vendidos

SELECT "Product Name", SUM(Sales) AS TotalSales
FROM superstore_clean
GROUP BY "Product Name"
ORDER BY TotalSales DESC
LIMIT 10;

