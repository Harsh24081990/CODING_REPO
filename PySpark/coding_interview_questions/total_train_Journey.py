Input: ( I want total distance covered by each train between chennai to delhi) -------- 
Source_city 	Dest_city 	Distance 	Train 
Chennai 		Nagpur 		15000 		A 
Nagpur 			Delhi 		12000 		A 
Chennai 		UP 			17000 		B 
UP 				Delhi 		6000 		B
 
output: ------- 
Source_City Dest_City Train Distance 
Chennai Delhi A 27000 
Chennai Delhi B 23000

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as _sum, lit

# 1. Create SparkSession
spark = SparkSession.builder.getOrCreate()

# 2. Sample data
data = [
    ("Chennai", "Nagpur", 15000, "A"),
    ("Nagpur", "Delhi", 12000, "A"),
    ("Chennai", "UP", 17000, "B"),
    ("UP", "Delhi", 6000, "B"),
    ("Mumbai", "Indore", 8000, "C")
]

columns = ["source_city", "dest_city", "distance", "train"]

df = spark.createDataFrame(data, columns)

# 3. Get trains that start from Chennai
trains_from_chennai = df.filter(col("source_city") == "Chennai") \
                        .select("train").distinct()

# 4. Get trains that end at Delhi
trains_to_delhi = df.filter(col("dest_city") == "Delhi") \
                    .select("train").distinct()

# 5. Join both to get trains that go from Chennai to Delhi
valid_trains = trains_from_chennai.intersect(trains_to_delhi)

# 6. Filter original dataframe for those valid trains
filtered_df = df.join(valid_trains, on="train", how="inner")

# 7. Group by train and calculate total distance
result = filtered_df.groupBy("train") \
    .agg(_sum("distance").alias("distance")) \
    .withColumn("source_city", lit("Chennai")) \
    .withColumn("dest_city", lit("Delhi")) \
    .select("source_city", "dest_city", "train", "distance")

# 8. Show result
result.show()
