## Solve without using self join
### Given is the stocks data for any retail store. We need to compare the price of each stock, for any given date from the previous date. Based on the price Comparision (between current date and previous date), make a decision (in price_change column) whether price has gone UP, DOWN or SAME ? If there is no previous date found, then give NULL.  

<img width="479" alt="image" src="https://github.com/user-attachments/assets/dd8ccc79-489c-4c08-874b-fb9e88e3267b" />

```python
df = spark.table("input__data")
df.show()
```

```python
#step1 -- calculate the difference between price of current and previous row. 

##### Syntax of lag function.
# window_spec = Window.partitionBy("partition_column").orderBy("order_column")
# lag("column_to_lag", offset_number, default_value).over(window_spec)

from pyspark.sql.window import Window
from pyspark.sql.functions import col, when, lag

window_spec = Window.partitionBy("stock_id").orderBy("date")
df1 = df.withColumn("price_diff", col("price") - lag("price", 1).over(window_spec))
                    
df1.show()                    



#step2 -- based on price_diff column , decide the value of "price_change" column. 

df2 = df1.select(col("stock_id"), col("date"), col("price"),
                 when (col("price_diff").isNull(), None)
                 .when (col("price_diff") == 0, "SAME")
                 .when (col("price_diff") > 0, "UP")
                  .when (col("price_diff") < 0, "DOWN").alias("Price_change")                          
                 )


df2.show()
```
