### Question 2
#### (A) Remove the # character from the given dataframe value using PySpark. 
#### Input --> Harsh##123##
#### Output --> Harsh123

#### (B) Remove all the special characters from the given dataframe using PySpark.
#### Input --> Harsh$@!&123#$
#### Output --> Harsh123

-----------
```python
inputdata = [("Harsh##123",)]
col_name = ["input"]

df = spark.createDataFrame(data=inputdata , schema=col_name )

df.show()


from pyspark.sql.functions import regexp_replace

df1 = df.select("input", regexp_replace("input", "#", "").alias("Cleaned_data"))

df1.show()

df2 = df.withColumn("Cleaned_data", regexp_replace("input", "#", ""))
df2.show()
```
------------------------------
```
data = [("Harsh$@!&123#$",)]
schema = ["bad_data"]

df = spark.createDataFrame(data=data , schema=schema )
df.show()



df1 = df.withColumn("Cleaned_data", regexp_replace("bad_data", "[^a-zA-Z0-9]", ""))

df1.show()
```
