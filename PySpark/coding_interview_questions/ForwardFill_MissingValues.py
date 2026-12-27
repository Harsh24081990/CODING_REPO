## Que: You have a DataFrame "sensor_data": 
	sensor_id (string)
	timestamp (timestamp)
	temperature (double)
	
The data may have missing temperature readings. 
Fill missing temperature values with the last known temperature per sensor (forward fill). Solve this using pyspark. 


## Soluction:- 
data = [
    ("sensor_1", "2024-01-01 10:00:00", 22.5),
    ("sensor_1", "2024-01-01 11:00:00", None),
    ("sensor_1", "2024-01-01 12:00:00", 23.0),
    ("sensor_1", "2024-01-01 13:00:00", None),
    ("sensor_2", "2024-01-01 10:30:00", None),
    ("sensor_2", "2024-01-01 11:30:00", 25.0),
    ("sensor_2", "2024-01-01 12:30:00", None)
]

schema = ["sensor_id", "timestamp", "temperature"]

df = spark.createDataFrame(data=data, schema=schema)

df.show()

from pyspark.sql.window import Window
from pyspark.sql.functions import last, col

window_spec = Window.partitionBy("sensor_id").orderBy("timestamp").rowsBetween(Window.unboundedPreceding, 0)

df1 = df.withColumn("temperature_filled",
                    last("temperature", ignorenulls=True).over(window_spec)
)

df1.show()
