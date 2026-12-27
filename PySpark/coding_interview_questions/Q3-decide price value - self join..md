### Given is the stocks data for any retail store. We need to compare the price of each stock, for any given date from the previous date. Based on the price Comparision (between current date and previous date), make a decision (in price_change column) whether price has gone UP, DOWN or SAME ? If there is no previous date found, then give NULL.  

<img width="479" alt="image" src="https://github.com/user-attachments/assets/dd8ccc79-489c-4c08-874b-fb9e88e3267b" />

```
dbutils.fs.rm("dbfs:/user/hive/warehouse/input__data", recurse=True)
```

```
%sql

--# 1 --> Create the source table. 
create table input__data
(
  stock_id STRING,
  date DATE,
  price DOUBLE
);


--# 2 --> Insert some sample rows into the source table. 
INSERT INTO input__data (stock_id, date, price) 
VALUES
('A', '2024-01-01', 150.0),
('A', '2024-01-02', 153.0),
('A', '2024-01-03', 153.0),
('A', '2024-01-04', 155.0),
('A', '2024-01-05', 145.0),
('B', '2024-01-01', 2800.0),
('B', '2024-01-02', 2825.0),
('B', '2024-01-03', 2825.0),
('B', '2024-01-04', 2790.0),
('C', '2024-01-01', 3800.0),
('C', '2024-01-02', 2825.0),
('C', '2024-01-02', 2825.0),
('C', '2024-01-03', 3790.0);
```



```SQL
--using sql
%sql
SELECT 
  A.stock_id, 
  A.date AS date, 
  A.price,
  CASE 
    WHEN B.price IS NULL THEN NULL
    WHEN A.price = B.price THEN 'SAME'
    WHEN A.price > B.price THEN 'UP'
    WHEN A.price < B.price THEN 'DOWN'
  END AS price_change
FROM stocks A
LEFT JOIN stocks B 
  ON A.stock_id = B.stock_id 
  AND A.date = DATEADD(DAY, 1, B.date)
ORDER BY A.stock_id, A.date;
```


```
--using sql (Lag function)
%sql

WITH CTE AS(
SELECT
  stock_id,
  date,
  price,
  price - LAG(price) OVER (PARTITION BY stock_id ORDER BY date) AS price_change
FROM stocks)
select stock_id,
        date,
        price,
        CASE WHEN price_change is null then NULL
              WHEN price_change > 0 then 'UP'
              WHEN price_change < 0 then 'DOWN'
              WHEN price_change = 0 then 'SAME'
        END AS PRICE_CHANGE
from CTE
```


### Using PySpark (SELF JOIN)

```
df = spark.table("input__data")
df.show()
df.printSchema()
```

```
df1 = df.alias("a")
df2 = df.alias('b')

from pyspark.sql.functions import col, date_add

df_join = df1.join(df2,
                   (col("a.stock_id") == col("b.stock_id")) &
                   ((date_add("a.date", -1)) == col("b.date")),
                   "left"
)

df_join.show()


df_result = df_join.withColumn("price_change", 
                               when (col("b.price").isNull(), None)
                               .when (col("a.price") == col("b.price"), "SAME")
                               .when (col("a.price") > col("b.price"), "UP")
                               .when (col("a.price") < col("b.price"), "DOWN")
                               )

df_result.show()


df_result.select(col("a.stock_id"),col("a.date"), col("a.price"), col("price_change"))\
    .show()   

#Tip : join -- use col() -- for referencing any column.
```



