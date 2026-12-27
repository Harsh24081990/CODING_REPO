## NOTE : Inside a python list, each tuple represent a row of dataframe AND each eliment of the tuple represent a column of the dataframe. hope this is perfect.

## 1 ✅ split()

#### The `split` function splits a string column into an array using a delimiter.

* **Syntax:**

```python
from pyspark.sql.functions import split
split("column_name", "delimiter")
```

* **Example:**

```python
from pyspark.sql.functions import split
data = [("John,Doe,USA",)]
df = spark.createDataFrame(data, ["info"])
df.select(split("info", ",").alias("info_split")).show(truncate=False)
```

📌 Output:

```
+----------------+
|info_split      |
+----------------+
|[John, Doe, USA]|
+----------------+
```

---

## 2 ✅ explode()

#### The `explode` function turns each element of an array or map column into a separate row.

* **Syntax:**

```python
from pyspark.sql.functions import explode
explode("array_column")
```

* **Example:**

```python
from pyspark.sql.functions import explode
data = [(["apple", "banana", "cherry"],)]
df = spark.createDataFrame(data, ["fruits"])
df.select(explode("fruits").alias("fruit")).show()
```

📌 Output:

```
+------+
|fruit |
+------+
|apple |
|banana|
|cherry|
+------+
```

---

## 3 ✅ posexplode()

#### The `posexplode` function returns a row for each element in the array, including the position (index).

* **Syntax:**

```python
from pyspark.sql.functions import posexplode
posexplode("array_column")
```

* **Example:**

```python
from pyspark.sql.functions import posexplode
data = [(["red", "green", "blue"],)]
df = spark.createDataFrame(data, ["colors"])
df.select(posexplode("colors").alias("pos", "color")).show()
```

📌 Output:

```
+---+-----+
|pos|color|
+---+-----+
|  0| red |
|  1|green|
|  2|blue |
+---+-----+
```

---

## 4 ✅ explode\_outer()

#### The `explode_outer` function is similar to `explode`, but keeps rows with null or empty arrays.

* **Syntax:**

```python
from pyspark.sql.functions import explode_outer
explode_outer("array_column")
```

* **Example:**

```python
from pyspark.sql.functions import explode_outer
data = [(["x", "y"],), (None,)]
df = spark.createDataFrame(data, ["letters"])
df.select(explode_outer("letters").alias("letter")).show()
```

📌 Output:

```
+------+
|letter|
+------+
|x     |
|y     |
|null  |
+------+
```

Perfect! Here's the **second batch** of commonly used PySpark functions, grouped by **column manipulation and regular expressions**:

---

## 5 ✅ regexp\_replace()

#### Replaces all substrings of a string column that match a regex pattern with a replacement.

* **Syntax:**

```python
from pyspark.sql.functions import regexp_replace
regexp_replace("column_name", "pattern", "replacement")
```

* **Example:**

```python
from pyspark.sql.functions import regexp_replace
data = [("foo123",), ("bar456",)]
df = spark.createDataFrame(data, ["text"])
df.select(regexp_replace("text", "\d+", "").alias("cleaned_text")).show()
```

📌 Output:

```
+------------+
|cleaned_text|
+------------+
|foo         |
|bar         |
+------------+
```

---

## 6 ✅ col()

#### Refers to a column by name (more flexible than using a string directly).

* **Syntax:**

```python
from pyspark.sql.functions import col
col("column_name")
```

* **Example:**

```python
from pyspark.sql.functions import col
data = [(1, "Alice"), (2, "Bob")]
df = spark.createDataFrame(data, ["id", "name"])
df.select(col("name")).show()
```

📌 Output:

```
+-----+
| name|
+-----+
|Alice|
|  Bob|
+-----+
```

---

## 7 ✅ alias()

#### Renames a column or expression in a `select`.

* **Syntax:**

```python
col("column_name").alias("new_name")
```

* **Example:**

```python
from pyspark.sql.functions import col
df.select(col("name").alias("full_name")).show()
```

📌 Output:

```
+---------+
|full_name|
+---------+
|   Alice |
|   Bob   |
+---------+
```

---

## 8 ✅ lit()

#### Creates a column with a literal value.

* **Syntax:**

```python
from pyspark.sql.functions import lit
lit(value)
```

* **Example:**

```python
from pyspark.sql.functions import lit
df.withColumn("country", lit("India")).show()
```

📌 Output:

```
+---+-----+-------+
| id| name|country|
+---+-----+-------+
|  1|Alice|  India|
|  2|  Bob|  India|
+---+-----+-------+
```

---

## 9 ✅ withColumn()

#### Adds or replaces a column using a new expression.

* **Syntax:**

```python
df.withColumn("new_column", expression)
```

* **Example:**

```python
from pyspark.sql.functions import col
df.withColumn("id_plus_10", col("id") + 10).show()
```

📌 Output:

```
+---+-----+-----------+
| id| name|id_plus_10 |
+---+-----+-----------+
|  1|Alice|        11 |
|  2|  Bob|        12 |
+---+-----+-----------+
```

---

## 10 ✅ select()

#### Selects a subset of columns or expressions from a DataFrame.

* **Syntax:**

```python
df.select("column1", "column2", ...)
```

* **Example:**

```python
df.select("id", "name").show()
```

📌 Output:

```
+---+-----+
| id| name|
+---+-----+
|  1|Alice|
|  2|  Bob|
+---+-----+
```

---

## 11 ✅ drop()

#### Removes one or more columns from a DataFrame.

* **Syntax:**

```python
df.drop("column_name")
```

* **Example:**

```python
df.drop("name").show()
```

📌 Output:

```
+---+
| id|
+---+
|  1|
|  2|
+---+
```

Here’s the **third batch** of PySpark functions — grouped under **date and time functions** 🕒:

---

## 12 ✅ current\_date()

#### Returns the current date in the default timezone.

* **Syntax:**

```python
from pyspark.sql.functions import current_date
current_date()
```

* **Example:**

```python
df.withColumn("today", current_date()).show()
```

📌 Output:

```
+---+-----+----------+
| id| name|     today|
+---+-----+----------+
|  1|Alice|2025-06-08|
|  2|  Bob|2025-06-08|
+---+-----+----------+
```

---

## 13 ✅ current\_timestamp()

#### Returns the current timestamp (date + time).

* **Syntax:**

```python
from pyspark.sql.functions import current_timestamp
current_timestamp()
```

* **Example:**

```python
df.withColumn("now", current_timestamp()).show()
```

📌 Output:

```
+---+-----+-----------------------+
| id| name|                   now|
+---+-----+-----------------------+
|  1|Alice|2025-06-08 10:24:12.111|
|  2|  Bob|2025-06-08 10:24:12.111|
+---+-----+-----------------------+
```

---

## 14 ✅ datediff()

#### Returns the number of days between two date columns.

* **Syntax:**

```python
from pyspark.sql.functions import datediff
datediff(end_date, start_date)
```

* **Example:**

```python
data = [("2025-06-01", "2025-06-08")]
df = spark.createDataFrame(data, ["start", "end"])
df.select(datediff("end", "start").alias("days_diff")).show()
```

📌 Output:

```
+---------+
|days_diff|
+---------+
|        7|
+---------+
```

---

## 15 ✅ months\_between()

#### Returns the number of months between two dates.

* **Syntax:**

```python
from pyspark.sql.functions import months_between
months_between(date1, date2)
```

* **Example:**

```python
data = [("2025-01-01", "2024-10-01")]
df = spark.createDataFrame(data, ["later", "earlier"])
df.select(months_between("later", "earlier").alias("months_diff")).show()
```

📌 Output:

```
+------------+
|months_diff |
+------------+
|        3.0 |
+------------+
```

---

## 16 ✅ add\_months()

#### Adds a specified number of months to a date column.

* **Syntax:**

```python
from pyspark.sql.functions import add_months
add_months(date_col, num_months)
```

* **Example:**

```python
data = [("2025-01-01",)]
df = spark.createDataFrame(data, ["dt"])
df.select(add_months("dt", 2).alias("plus_2_months")).show()
```

📌 Output:

```
+--------------+
|plus_2_months |
+--------------+
|    2025-03-01|
+--------------+
```

---

## 17 ✅ date\_add()

#### Adds a specified number of days to a date column.

* **Syntax:**

```python
from pyspark.sql.functions import date_add
date_add(date_col, num_days)
```

* **Example:**

```python
df.select(date_add(current_date(), 5).alias("add_5_days")).show()
```

📌 Output:

```
+------------+
| add_5_days |
+------------+
| 2025-06-13 |
+------------+
```

---

## 18 ✅ date\_sub()

#### Subtracts a specified number of days from a date column.

* **Syntax:**

```python
from pyspark.sql.functions import date_sub
date_sub(date_col, num_days)
```

* **Example:**

```python
df.select(date_sub(current_date(), 5).alias("sub_5_days")).show()
```

📌 Output:

```
+------------+
| sub_5_days |
+------------+
| 2025-06-03 |
+------------+
```


### 19 ✅ year()

**Description:**
Extracts the **year** part from a DateType or TimestampType column.

**Syntax:**

```python
from pyspark.sql.functions import year

df.select(year("date_column"))
```

**Example:**

```python
data = [("2025-06-08",), ("2023-11-25",)]
df = spark.createDataFrame(data, ["date"])
df = df.select(year("date").alias("year"))
df.show()
```

**📌 Output:**

```
+----+
|year|
+----+
|2025|
|2023|
+----+
```

---

### 20 ✅ month()

**Description:**
Extracts the **month** (1 to 12) from a DateType or TimestampType column.

**Syntax:**

```python
from pyspark.sql.functions import month

df.select(month("date_column"))
```

**Example:**

```python
data = [("2025-06-08",), ("2023-11-25",)]
df = spark.createDataFrame(data, ["date"])
df = df.select(month("date").alias("month"))
df.show()
```

**📌 Output:**

```
+-----+
|month|
+-----+
|    6|
|   11|
+-----+
```

---

### 21 ✅ dayofmonth()

**Description:**
Extracts the **day of the month** (1 to 31) from a DateType or TimestampType column.

**Syntax:**

```python
from pyspark.sql.functions import dayofmonth

df.select(dayofmonth("date_column"))
```

**Example:**

```python
data = [("2025-06-08",), ("2023-11-25",)]
df = spark.createDataFrame(data, ["date"])
df = df.select(dayofmonth("date").alias("day"))
df.show()
```

**📌 Output:**

```
+---+
|day|
+---+
|  8|
| 25|
+---+
```


---

### 22 ✅ count()

**Description:**
Returns the number of rows or the number of non-null values in a column.

**Syntax:**

```python
from pyspark.sql.functions import count

count(col)
count("*")  # counts all rows
```

**Example:**

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import count

spark = SparkSession.builder.getOrCreate()

data = [("Alice", 2000), ("Bob", 3000), ("Carol", None)]
columns = ["name", "salary"]

df = spark.createDataFrame(data, columns)
df.show()

# Count non-null salaries
df.select(count("salary").alias("salary_count")).show()

# Count all rows
df.select(count("*").alias("total_rows")).show()
```

**📌 Output:**

```
+-----+------+
| name|salary|
+-----+------+
|Alice|  2000|
|  Bob|  3000|
|Carol|  null|
+-----+------+

+------------+
|salary_count|
+------------+
|           2|
+------------+

+----------+
|total_rows|
+----------+
|         3|
+----------+
```

---

### 23 ✅ sum()

**Description:**
Calculates the sum of values in a numeric column.

**Syntax:**

```python
from pyspark.sql.functions import sum

sum(col)
```

**Example:**

```python
from pyspark.sql.functions import sum

df.select(sum("salary").alias("total_salary")).show()
```

**📌 Output:**

```
+------------+
|total_salary|
+------------+
|        5000|
+------------+
```

---

### 24 ✅ `avg()` / `mean()`

**Description:**
Calculates the average (mean) value of a numeric column.

**Syntax:**

```python
from pyspark.sql.functions import avg, mean

avg(col)
mean(col)
```

**Example:**

```python
from pyspark.sql.functions import avg

df.select(avg("salary").alias("average_salary")).show()
```

**📌 Output:**

```
+--------------+
|average_salary|
+--------------+
|        2500.0|
+--------------+
```

---

### 25 ✅ `max()`

**Description:**
Finds the maximum value in a column.

**Syntax:**

```python
from pyspark.sql.functions import max

max(col)
```

**Example:**

```python
from pyspark.sql.functions import max

df.select(max("salary").alias("max_salary")).show()
```

**📌 Output:**

```
+----------+
|max_salary|
+----------+
|      3000|
+----------+
```

---

### 26 ✅ `min()`

**Description:**
Finds the minimum value in a column.

**Syntax:**

```python
from pyspark.sql.functions import min

min(col)
```

**Example:**

```python
from pyspark.sql.functions import min

df.select(min("salary").alias("min_salary")).show()
```

**📌 Output:**

```
+----------+
|min_salary|
+----------+
|      2000|
+----------+
```

---

### 27 ✅ `countDistinct()`

**Description:**
Counts the number of distinct (unique) values in a column.

**Syntax:**

```python
from pyspark.sql.functions import countDistinct

countDistinct(col)
```

**Example:**

```python
data = [("Alice", "HR"), ("Bob", "IT"), ("Carol", "HR")]
columns = ["name", "department"]

df2 = spark.createDataFrame(data, columns)
df2.show()

df2.select(countDistinct("department").alias("distinct_departments")).show()
```

**📌 Output:**

```
+-----+----------+
| name|department|
+-----+----------+
|Alice|        HR|
|  Bob|        IT|
|Carol|        HR|
+-----+----------+

+-------------------+
|distinct_departments|
+-------------------+
|                  2|
+-------------------+
```

---

Great! Continuing from #25 with more useful aggregation and related functions:

---

### 28 ✅ `approx_count_distinct()`

**Description:**
Estimates the number of distinct values in a column using HyperLogLog algorithm — faster but approximate.

**Syntax:**

```python
from pyspark.sql.functions import approx_count_distinct

approx_count_distinct(col, rsd=0.05)
```

* `rsd` is the maximum relative standard deviation allowed (default 0.05).

**Example:**

```python
from pyspark.sql.functions import approx_count_distinct

df2.select(approx_count_distinct("department").alias("approx_distinct_departments")).show()
```

**📌 Output:**

```
+-------------------------+
|approx_distinct_departments|
+-------------------------+
|                        2|
+-------------------------+
```

---

### 29 ✅ `first()`

**Description:**
Returns the first value in a column (according to the ordering in a window or dataset).

**Syntax:**

```python
from pyspark.sql.functions import first

first(col, ignorenulls=False)
```

* `ignorenulls=True` ignores null values.

**Example:**

```python
from pyspark.sql.functions import first

df.select(first("salary").alias("first_salary")).show()
```

**📌 Output:**

```
+------------+
|first_salary|
+------------+
|        2000|
+------------+
```

---

### 30 ✅ `last()`

**Description:**
Returns the last value in a column (according to the ordering in a window or dataset).

**Syntax:**

```python
from pyspark.sql.functions import last

last(col, ignorenulls=False)
```

* `ignorenulls=True` ignores nulls.

**Example:**

```python
from pyspark.sql.functions import last

df.select(last("salary").alias("last_salary")).show()
```

**📌 Output:**

```
+-----------+
|last_salary|
+-----------+
|       null|
+-----------+
```

---

### 31 ✅ `collect_list()`

**Description:**
Aggregates all values of a column into a list (including duplicates).

**Syntax:**

```python
from pyspark.sql.functions import collect_list

collect_list(col)
```

**Example:**

```python
df2.groupBy("department").agg(collect_list("name").alias("names")).show(truncate=False)
```

**📌 Output:**

```
+----------+------------+
|department|names       |
+----------+------------+
|HR        |[Alice, Carol]|
|IT        |[Bob]       |
+----------+------------+
```

---

### 32 ✅ `collect_set()`

**Description:**
Aggregates all unique values of a column into a set (duplicates removed).

**Syntax:**

```python
from pyspark.sql.functions import collect_set

collect_set(col)
```

**Example:**

```python
data = [("Alice", "HR"), ("Bob", "IT"), ("Carol", "HR"), ("Dave", "IT")]
df3 = spark.createDataFrame(data, ["name", "department"])

df3.groupBy("department").agg(collect_set("name").alias("unique_names")).show(truncate=False)
```

**📌 Output:**

```
+----------+--------------+
|department|unique_names  |
+----------+--------------+
|HR        |[Alice, Carol]|
|IT        |[Bob, Dave]   |
+----------+--------------+
```

---

### 33 ✅ `variance()` / `var_samp()`

**Description:**
Calculates the sample variance of a numeric column.

**Syntax:**

```python
from pyspark.sql.functions import variance, var_samp

variance(col)
var_samp(col)
```

**Example:**

```python
from pyspark.sql.functions import variance

df.select(variance("salary").alias("salary_variance")).show()
```

**📌 Output:**

```
+-----------------+
|  salary_variance|
+-----------------+
|500000.0         |
+-----------------+
```

---

### 34 ✅ `stddev()` / `stddev_samp()`

**Description:**
Calculates the sample standard deviation of a numeric column.

**Syntax:**

```python
from pyspark.sql.functions import stddev, stddev_samp

stddev(col)
stddev_samp(col)
```

**Example:**

```python
from pyspark.sql.functions import stddev

df.select(stddev("salary").alias("salary_stddev")).show()
```

**📌 Output:**

```
+-------------+
|salary_stddev|
+-------------+
|707.10678    |
+-------------+
```

---

Good catch! The `collect()` function is different from `collect_list()` and `collect_set()`. It’s a DataFrame action, not a column aggregation function, but still very important.

Here’s the detailed doc for `collect()`:

---

### 35 ✅ `collect()`

**Description:**
Returns all the rows of the DataFrame as a list of `Row` objects to the driver (local machine). It **collects** the entire DataFrame content in memory on the driver, so use carefully with large datasets.

**Syntax:**

```python
df.collect()
```

**Example:**

```python
data = [("Alice", 2000), ("Bob", 3000)]
df = spark.createDataFrame(data, ["name", "salary"])

rows = df.collect()
print(rows)
```

**📌 Output:**

```
[Row(name='Alice', salary=2000), Row(name='Bob', salary=3000)]
```

---

**Key Note:**

* `collect()` is an **action** and triggers computation immediately.
* It returns the entire DataFrame data as a list of Rows on the driver.
* Not to be confused with `collect_list()` or `collect_set()` which are aggregation **functions** used inside `agg()` or `select()`.

---

### 36 ✅ `lag()`

**Description:**
Returns the **previous row value** of a column over a window (i.e., lagging behind the current row by `n` positions).

**Syntax:**

```python
from pyspark.sql.window import Window
from pyspark.sql.functions import lag

windowSpec = Window.partitionBy("id").orderBy("date")
df.withColumn("prev_value", lag("value", 1).over(windowSpec))
```

**Example:**

```python
data = [(1, "2024-01-01", 100),
        (1, "2024-01-02", 150),
        (1, "2024-01-03", 200)]
df = spark.createDataFrame(data, ["id", "date", "sales"])

from pyspark.sql.window import Window
from pyspark.sql.functions import lag

windowSpec = Window.partitionBy("id").orderBy("date")
df = df.withColumn("prev_sales", lag("sales", 1).over(windowSpec))
df.show()
```

**📌 Output:**

```
+---+----------+-----+----------+
| id|      date|sales|prev_sales|
+---+----------+-----+----------+
|  1|2024-01-01|  100|      null|
|  1|2024-01-02|  150|       100|
|  1|2024-01-03|  200|       150|
+---+----------+-----+----------+
```

---

### 37 ✅ `lead()`

**Description:**
Returns the **next row value** of a column over a window (i.e., leading ahead of the current row by `n` positions).

**Syntax:**

```python
from pyspark.sql.window import Window
from pyspark.sql.functions import lead

windowSpec = Window.partitionBy("id").orderBy("date")
df.withColumn("next_value", lead("value", 1).over(windowSpec))
```

**Example:**

```python
from pyspark.sql.functions import lead

df = df.withColumn("next_sales", lead("sales", 1).over(windowSpec))
df.show()
```

**📌 Output:**

```
+---+----------+-----+----------+----------+
| id|      date|sales|prev_sales|next_sales|
+---+----------+-----+----------+----------+
|  1|2024-01-01|  100|      null|       150|
|  1|2024-01-02|  150|       100|       200|
|  1|2024-01-03|  200|       150|      null|
+---+----------+-----+----------+----------+
```

---

Great! Continuing from **function 38**, here are the next **key window functions** used in PySpark:

---

### 38 ✅ `row_number()`

**Description:**
Assigns a **unique, sequential number** to each row within a window partition, starting from 1.

**Syntax:**

```python
from pyspark.sql.functions import row_number
from pyspark.sql.window import Window

windowSpec = Window.partitionBy("id").orderBy("date")
df.withColumn("row_num", row_number().over(windowSpec))
```

**Example:**

```python
data = [(1, "2024-01-01", 100),
        (1, "2024-01-02", 100),
        (1, "2024-01-03", 100)]
df = spark.createDataFrame(data, ["id", "date", "sales"])

from pyspark.sql.functions import row_number
from pyspark.sql.window import Window

windowSpec = Window.partitionBy("id").orderBy("date")
df = df.withColumn("row_num", row_number().over(windowSpec))
df.show()
```

**📌 Output:**

```
+---+----------+-----+--------+
| id|      date|sales|row_num |
+---+----------+-----+--------+
|  1|2024-01-01|  100|       1|
|  1|2024-01-02|  100|       2|
|  1|2024-01-03|  100|       3|
+---+----------+-----+--------+
```

---

### 39 ✅ `rank()`

**Description:**
Assigns a **rank to rows** within a window partition, with possible **gaps** in rank values for tied rows.

**Syntax:**

```python
from pyspark.sql.functions import rank
windowSpec = Window.partitionBy("id").orderBy("sales")
df.withColumn("rank", rank().over(windowSpec))
```

**Example:**

```python
data = [(1, "2024-01-01", 100),
        (1, "2024-01-02", 200),
        (1, "2024-01-03", 200)]
df = spark.createDataFrame(data, ["id", "date", "sales"])

from pyspark.sql.functions import rank
windowSpec = Window.partitionBy("id").orderBy("sales")
df = df.withColumn("rank", rank().over(windowSpec))
df.show()
```

**📌 Output:**

```
+---+----------+-----+----+
| id|      date|sales|rank|
+---+----------+-----+----+
|  1|2024-01-01|  100|   1|
|  1|2024-01-02|  200|   2|
|  1|2024-01-03|  200|   2|
+---+----------+-----+----+
```

---

### 40 ✅ `dense_rank()`

**Description:**
Similar to `rank()`, but without gaps in ranking values when there are ties.

**Syntax:**

```python
from pyspark.sql.functions import dense_rank
df.withColumn("dense_rank", dense_rank().over(windowSpec))
```

**Example:**

```python
from pyspark.sql.functions import dense_rank

df = df.withColumn("dense_rank", dense_rank().over(windowSpec))
df.show()
```

**📌 Output:**

```
+---+----------+-----+----+-----------+
| id|      date|sales|rank|dense_rank|
+---+----------+-----+----+-----------+
|  1|2024-01-01|  100|   1|          1|
|  1|2024-01-02|  200|   2|          2|
|  1|2024-01-03|  200|   2|          2|
+---+----------+-----+----+-----------+
```

---

### 41 ✅ `ntile()`

**Description:**
Divides rows into `n` buckets and assigns each row a bucket number from 1 to `n`, as evenly as possible.

**Syntax:**

```python
from pyspark.sql.functions import ntile
df.withColumn("bucket", ntile(n).over(windowSpec))
```

**Example:**

```python
from pyspark.sql.functions import ntile

windowSpec = Window.orderBy("sales")
df = df.withColumn("bucket", ntile(2).over(windowSpec))  # 2 buckets
df.show()
```

**📌 Output:**

```
+---+----------+-----+------+
| id|      date|sales|bucket|
+---+----------+-----+------+
|  1|2024-01-01|  100|     1|
|  1|2024-01-02|  200|     2|
|  1|2024-01-03|  200|     2|
+---+----------+-----+------+
```

---

 ### 42 Other useful functions which can be used along with Window:-
- .rowsBetween(<start>, <end>)
- start and end values can be given by following:-

| Function                    | Meaning                                     |
| --------------------------- | ------------------------------------------- |
| `Window.unboundedPreceding` | Start from **first row** in the partition   |
| `Window.currentRow`         | Start or end **at current row**             |
| `Window.unboundedFollowing` | Continue till the **last row** in partition |

- also we can use numbers as well to define start and end values where 0 means current row, -1 means previous row and 1 means next row.
- Note: here rowsBetween is not a Window funcation but it's a window frame specification method.





