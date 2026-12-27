## Question 5
You are given a DataFrame containing user IDs and their list of favorite technical skills.  Write PySpark code to flatten this structure so that each user-language pair appears in a separate row. 

<img width="374" alt="image" src="https://github.com/user-attachments/assets/9979f496-3b65-4df5-a89d-c91eab4c448f" />
<img width="380" alt="image" src="https://github.com/user-attachments/assets/4baa42a5-b0b5-4392-8d81-3696015f29ad" />


-----------------------------


```python
data = [(1,"Harsh",["Python", "SQL", "Java"]), (2,"Harry",["Scala", "Python"]), (3,"jack",["R", ".NET"])]

df = spark.createDataFrame(data, ["id", "name", "skills"])

df.show()
df.printSchema()
```


```python
from pyspark.sql.functions import explode, posexplode

df1 = df.select("id","name", explode("skills").alias("skill"))
df1.show()

df2 = df.select("id", "name", posexplode("skills").alias("index", "skill"))
df2.show()

```


