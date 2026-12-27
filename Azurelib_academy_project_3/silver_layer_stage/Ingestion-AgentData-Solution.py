# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC <b> Load all the new rows from bronze layer Agent table which is yet not merged

# COMMAND ----------

# MAGIC %md
# MAGIC <b> Remove all rows where Barnch Id not exist in Branch table

# COMMAND ----------

# MAGIC %md
# MAGIC <b> Ensure all the phone have valid 10 digit phone no.

# COMMAND ----------

df = spark.sql("""
    SELECT
        a.*
    FROM bronzelayer.agent AS a
    INNER JOIN bronzelayer.branch AS b
        ON a.branch_id = b.branch_id
    WHERE
        a.merge_flag = FALSE
        AND LENGTH(a.agent_phone) = 10
""")

display(df)

# COMMAND ----------

#pySpark way of writing above logic:
from pyspark.sql.functions import col, length

df_agent = spark.table("bronzelayer.agent")
df_branch = spark.table("bronzelayer.branch")

df = (
    df_agent.alias("a").join(df_branch.alias("b"),
    col("a.branch_id") == col("b.branch_id"),
    "inner"
    )
    .filter(
        (col("a.merge_flag") == False) &
        (length(col("a.agent_phone")) == 10)
    )
    .select("a.*")
)

display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC <b>Replace all the empty email with 'admin@azurelib.com'
# MAGIC
# MAGIC ##### to replace empty with something we can use regexp_replace function.
# MAGIC ##### to replace NULL with something we can use function fillna.

# COMMAND ----------

df.createOrReplaceTempView("agent_temp")

df_email = spark.sql("""
    SELECT
        a.agent_id,
        a.agent_name,
        a.agent_phone,
        a.branch_id,
        a.create_timestamp,
        regexp_replace(a.agent_email, '', 'admin@azurelib.com') AS agent_email
    FROM agent_temp a
    WHERE a.agent_email = ''

    UNION

    SELECT
        a.agent_id,
        a.agent_name,
        a.agent_phone,
        a.branch_id,
        a.create_timestamp,
        a.agent_email
    FROM agent_temp a
    WHERE a.agent_email != ''
""")

display(df_email)



# COMMAND ----------

# Using fillna function - to replace NULL values with something. 

df = df.fillna({'agent_phone_number': 'azurelib@gmail.com'})

# COMMAND ----------

# MAGIC %md
# MAGIC <b>Add the merged_date_timestamp (current timesatmp)

# COMMAND ----------

#df_final = df_email.withColumn("merged_timestamp", current_timestamp())
df_email.createOrReplaceTempView("clean_agent")

spark.sql("""
    MERGE INTO silverlayer.agent AS T
    USING clean_agent AS S
    ON T.agent_id = S.agent_id
    WHEN MATCHED THEN
        UPDATE SET
            T.agent_phone       = S.agent_phone,
            T.agent_email       = S.agent_email,
            T.agent_name        = S.agent_name,
            T.branch_id         = S.branch_id,
            T.create_Timestamp  = S.create_Timestamp,
            T.merged_timestamp  = current_timestamp()
    WHEN NOT MATCHED THEN
        INSERT (
            agent_phone,
            agent_email,
            agent_name,
            branch_id,
            create_Timestamp,
            merged_timestamp,
            agent_id
        )
        VALUES (
            S.agent_phone,
            S.agent_email,
            S.agent_name,
            S.branch_id,
            S.create_Timestamp,
            current_timestamp(),
            S.agent_id
        )
""")



# COMMAND ----------

spark.sql("update bronzelayer.agent set merge_flag =True WHERE merge_flag = false")