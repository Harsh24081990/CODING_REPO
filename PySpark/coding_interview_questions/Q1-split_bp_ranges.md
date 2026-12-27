
#### Question 1: Below is a spark dataframe which has only 1 columns named "BP_Range".  
#### Convert this single column into 2 columns named "Lower_BP" and "Higher_BP" 

  
<img width="362" alt="image" src="https://github.com/user-attachments/assets/66c7a38f-5749-4889-b33e-abf0ca8bb97f" />

--------------------------------------------------------------------------- 

```python
bpdata = [("78/121",), ("110/114",), ("80/120",), ("130/158",), ("60/90",)]
columnname = ["BP_Range"]

df = spark.createDataFrame(data=bpdata, schema=columnname)
df.show()

from pyspark.sql.functions import split

# FIrst way
df_result = df.select(split("BP_Range", "/")[0].alias("Lower_BP"),
                      split("BP_Range", "/")[1].alias("Upper_BP"))
df_result.show()

# second way

df_result2 = (df.withColumn("Lower_BP", split("BP_Range", "/")[0])
               .withColumn("Higher_BP", split("BP_Range", "/")[1])
)

df_result2.select("Lower_BP", "Higher_BP").show()
```

----------

  

  
