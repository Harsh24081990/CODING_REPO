## ✅ Most Commonly Used PySpark Functions

---

### 🔹 **String Functions**

| Function              | Description                                    |
| --------------------- | ---------------------------------------------- |
| `split()`             | Splits a string column into an array           |
| `regexp_replace()`    | Replaces substrings using a regular expression |
| `lower()` / `upper()` | Converts string to lowercase or uppercase      |
| `trim()`              | Removes leading and trailing whitespaces       |
| `concat()`            | Concatenates multiple string columns           |
| `substr()`            | Extracts a substring                           |

---

### 🔹 **Array/Map Functions**

| Function           | Description                                                   |
| ------------------ | ------------------------------------------------------------- |
| `explode()`        | Flattens an array or map into multiple rows                   |
| `explode_outer()`  | Like `explode()`, but includes rows with null or empty arrays |
| `posexplode()`     | Explodes with the position (index) of each element            |
| `size()`           | Returns the number of elements in an array or map             |
| `array_contains()` | Returns true if array contains a specific value               |

---

### 🔹 **Conditional Functions**

| Function                   | Description                                  |
| -------------------------- | -------------------------------------------- |
| `when()`                   | Conditional logic similar to SQL `CASE WHEN` |
| `when().otherwise()`       | Adds an else condition to `when()`           |
| `isNull()` / `isNotNull()` | Checks if a column is null or not            |

---

### 🔹 **Aggregate Functions**

| Function          | Description                          |
| ----------------- | ------------------------------------ |
| `count()`         | Counts the number of non-null values |
| `sum()`           | Computes the sum of values           |
| `avg()`           | Computes the average of values       |
| `min()` / `max()` | Finds the minimum or maximum value   |

---

### 🔹 **Window Functions**

| Function       | Description                                                |
| -------------- | ---------------------------------------------------------- |
| `lag()`        | Returns the previous row's value within a window           |
| `lead()`       | Returns the next row's value within a window               |
| `row_number()` | Assigns a row number to each row within a window partition |
| `rank()`       | Assigns a rank to each row with possible gaps              |
| `dense_rank()` | Assigns a rank without gaps in ranking sequence            |

---

### 🔹 **Date/Time Functions**

| Function                              | Description                                  |
| ------------------------------------- | -------------------------------------------- |
| `current_date()`                      | Returns the current system date              |
| `current_timestamp()`                 | Returns the current system timestamp         |
| `datediff()`                          | Returns the number of days between two dates |
| `date_add()` / `date_sub()`           | Adds/subtracts days to/from a date           |
| `year()` / `month()` / `dayofmonth()` | Extracts parts of a date                     |

---

### 🔹 **Miscellaneous Functions**

| Function       | Description                                            |
| -------------- | ------------------------------------------------------ |
| `col()`        | Refers to a column by name                             |
| `lit()`        | Creates a column with a literal value                  |
| `withColumn()` | Adds or replaces a column in the DataFrame             |
| `select()`     | Selects one or more columns                            |
| `drop()`       | Removes one or more columns from the DataFrame         |
| `alias()`      | Renames a column (used with `select()` or expressions) |

---

