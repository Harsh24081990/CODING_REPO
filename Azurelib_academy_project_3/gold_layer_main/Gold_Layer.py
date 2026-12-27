# Databricks notebook source
# MAGIC %md
# MAGIC <b> 1. Sales By Policy Type and Month: </b>
# MAGIC This table would contain the total sales for each policy type and each month. It would be used to analyze the performance of different policy types over time.

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS goldlayer.sales_by_policy (
# MAGIC     policy_type          STRING,
# MAGIC     sales_month          TIMESTAMP,
# MAGIC     total_policies_sold  BIGINT,
# MAGIC     total_sales_amount   DECIMAL(18,2),
# MAGIC     updated_timestamp    TIMESTAMP
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE OR REPLACE TEMP VIEW vw_gold_sales_by_policy AS
# MAGIC SELECT
# MAGIC     p.policy_type,
# MAGIC     DATE_TRUNC('MONTH', p.start_date) AS sales_month,
# MAGIC     COUNT(DISTINCT p.policy_id) AS total_policies_sold,
# MAGIC     SUM(p.premium_amount) AS total_sales_amount
# MAGIC FROM silverlayer.policy AS p
# MAGIC WHERE
# MAGIC     p.policy_type IS NOT NULL
# MAGIC     AND p.start_date IS NOT NULL
# MAGIC     AND p.premium_amount IS NOT NULL
# MAGIC GROUP BY
# MAGIC     p.policy_type,
# MAGIC     DATE_TRUNC('MONTH', p.start_date);

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC MERGE INTO goldlayer.sales_by_policy AS T
# MAGIC USING vw_gold_sales_by_policy AS S
# MAGIC     ON T.policy_type = S.policy_type
# MAGIC     AND T.sales_month = S.sales_month
# MAGIC
# MAGIC WHEN MATCHED THEN
# MAGIC     UPDATE SET
# MAGIC         T.total_policies_sold = S.total_policies_sold,
# MAGIC         T.total_sales_amount  = S.total_sales_amount,
# MAGIC         T.updated_timestamp   = current_timestamp()
# MAGIC
# MAGIC WHEN NOT MATCHED THEN
# MAGIC     INSERT (
# MAGIC         policy_type,
# MAGIC         sales_month,
# MAGIC         total_policies_sold,
# MAGIC         total_sales_amount,
# MAGIC         updated_timestamp
# MAGIC     )
# MAGIC     VALUES (
# MAGIC         S.policy_type,
# MAGIC         S.sales_month,
# MAGIC         S.total_policies_sold,
# MAGIC         S.total_sales_amount,
# MAGIC         current_timestamp()
# MAGIC     );

# COMMAND ----------

# MAGIC %md
# MAGIC <b>2. Premiums By Agent and Branch: </b>
# MAGIC This table would contain the total premiums earned by each agent and each branch. It would be used to identify the top-performing agents and branches and to allocate resources accordingly.

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS goldlayer.premiums_by_agent_branch (
# MAGIC     agent_id              BIGINT,
# MAGIC     agent_name            STRING,
# MAGIC     branch_id             BIGINT,
# MAGIC     branch_name           STRING,
# MAGIC     total_policies        BIGINT,
# MAGIC     total_premium_amount  DECIMAL(18,2),
# MAGIC     updated_timestamp     TIMESTAMP
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE OR REPLACE TEMP VIEW vw_gold_premiums_by_agent_branch AS
# MAGIC SELECT
# MAGIC     a.agent_id,
# MAGIC     a.agent_name,
# MAGIC     b.branch_id,
# MAGIC     b.branch_name,
# MAGIC     COUNT(DISTINCT p.policy_id) AS total_policies,
# MAGIC     SUM(p.premium_amount) AS total_premium_amount
# MAGIC FROM silverlayer.policy AS p
# MAGIC INNER JOIN silverlayer.agent AS a
# MAGIC     ON p.agent_id = a.agent_id
# MAGIC INNER JOIN silverlayer.branch AS b
# MAGIC     ON a.branch_id = b.branch_id
# MAGIC WHERE
# MAGIC     p.premium_amount IS NOT NULL
# MAGIC     AND p.premium_amount > 0
# MAGIC GROUP BY
# MAGIC     a.agent_id,
# MAGIC     a.agent_name,
# MAGIC     b.branch_id,
# MAGIC     b.branch_name;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC MERGE INTO goldlayer.premiums_by_agent_branch AS T
# MAGIC USING vw_gold_premiums_by_agent_branch AS S
# MAGIC     ON T.agent_id = S.agent_id
# MAGIC     AND T.branch_id = S.branch_id
# MAGIC
# MAGIC WHEN MATCHED THEN
# MAGIC     UPDATE SET
# MAGIC         T.agent_name           = S.agent_name,
# MAGIC         T.branch_name          = S.branch_name,
# MAGIC         T.total_policies       = S.total_policies,
# MAGIC         T.total_premium_amount = S.total_premium_amount,
# MAGIC         T.updated_timestamp    = current_timestamp()
# MAGIC
# MAGIC WHEN NOT MATCHED THEN
# MAGIC     INSERT (
# MAGIC         agent_id,
# MAGIC         agent_name,
# MAGIC         branch_id,
# MAGIC         branch_name,
# MAGIC         total_policies,
# MAGIC         total_premium_amount,
# MAGIC         updated_timestamp
# MAGIC     )
# MAGIC     VALUES (
# MAGIC         S.agent_id,
# MAGIC         S.agent_name,
# MAGIC         S.branch_id,
# MAGIC         S.branch_name,
# MAGIC         S.total_policies,
# MAGIC         S.total_premium_amount,
# MAGIC         current_timestamp()
# MAGIC     );

# COMMAND ----------

# MAGIC %md
# MAGIC <b>3. Claims By Policy Type and Status:</b>
# MAGIC  This table would contain the number and amount of claims by policy type and claim status. It would be used to monitor the claims process and identify any trends or issues.

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS goldlayer.claims_by_policy_type_and_status (
# MAGIC     policy_type          STRING,
# MAGIC     claim_status         STRING,
# MAGIC     total_claims         BIGINT,
# MAGIC     total_claim_amount   DECIMAL(18,2),
# MAGIC     updated_timestamp    TIMESTAMP
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW vw_gold_claims_by_policy_type_and_status
# MAGIC AS
# MAGIC SELECT
# MAGIC     policy_type,
# MAGIC     claim_status,
# MAGIC     COUNT(*) AS total_claims,
# MAGIC     SUM(claim_amount) AS total_claim_amount
# MAGIC FROM silverlayer.claim c
# MAGIC JOIN silverlayer.policy p
# MAGIC     ON c.policy_id = p.policy_id
# MAGIC GROUP BY
# MAGIC     policy_type,
# MAGIC     claim_status
# MAGIC HAVING
# MAGIC     p.policy_type IS NOT NULL;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC MERGE INTO goldlayer.claims_by_policy_type_and_status AS T
# MAGIC USING vw_gold_claims_by_policy_type_and_status AS S
# MAGIC     ON T.policy_type = S.policy_type
# MAGIC     AND T.claim_status <=> S.claim_status
# MAGIC
# MAGIC WHEN MATCHED THEN
# MAGIC     UPDATE SET
# MAGIC         T.total_claims        = S.total_claims,
# MAGIC         T.total_claim_amount  = S.total_claim_amount,
# MAGIC         T.updated_timestamp   = current_timestamp()
# MAGIC
# MAGIC WHEN NOT MATCHED THEN
# MAGIC     INSERT (
# MAGIC         policy_type,
# MAGIC         claim_status,
# MAGIC         total_claims,
# MAGIC         total_claim_amount,
# MAGIC         updated_timestamp
# MAGIC     )
# MAGIC     VALUES (
# MAGIC         S.policy_type,
# MAGIC         S.claim_status,
# MAGIC         S.total_claims,
# MAGIC         S.total_claim_amount,
# MAGIC         current_timestamp()
# MAGIC     );

# COMMAND ----------

# MAGIC %md
# MAGIC <b>4. Sales By Agent and Branch: </b>
# MAGIC This table would contain the total sales for each agent and each branch. It would be used to identify the top-performing agents and branches and to allocate resources accordingly.

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS goldlayer.sales_by_agent_branch (
# MAGIC     agent_id              BIGINT,
# MAGIC     agent_name            STRING,
# MAGIC     branch_id             BIGINT,
# MAGIC     branch_name           STRING,
# MAGIC     total_policies_sold   BIGINT,
# MAGIC     total_sales_amount    DECIMAL(18,2),
# MAGIC     updated_timestamp     TIMESTAMP
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE OR REPLACE TEMP VIEW vw_gold_sales_by_agent_branch AS
# MAGIC SELECT
# MAGIC     a.agent_id,
# MAGIC     a.agent_name,
# MAGIC     b.branch_id,
# MAGIC     b.branch_name,
# MAGIC     COUNT(DISTINCT p.policy_id) AS total_policies_sold,
# MAGIC     SUM(p.premium_amount) AS total_sales_amount
# MAGIC FROM silverlayer.policy AS p
# MAGIC INNER JOIN silverlayer.agent AS a
# MAGIC     ON p.agent_id = a.agent_id
# MAGIC INNER JOIN silverlayer.branch AS b
# MAGIC     ON a.branch_id = b.branch_id
# MAGIC WHERE
# MAGIC     p.policy_id IS NOT NULL
# MAGIC     AND p.premium_amount IS NOT NULL
# MAGIC     AND p.premium_amount > 0
# MAGIC GROUP BY
# MAGIC     a.agent_id,
# MAGIC     a.agent_name,
# MAGIC     b.branch_id,
# MAGIC     b.branch_name;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC MERGE INTO goldlayer.sales_by_agent_branch AS T
# MAGIC USING vw_gold_sales_by_agent_branch AS S
# MAGIC     ON T.agent_id = S.agent_id
# MAGIC     AND T.branch_id = S.branch_id
# MAGIC
# MAGIC WHEN MATCHED THEN
# MAGIC     UPDATE SET
# MAGIC         T.agent_name           = S.agent_name,
# MAGIC         T.branch_name          = S.branch_name,
# MAGIC         T.total_policies_sold  = S.total_policies_sold,
# MAGIC         T.total_sales_amount   = S.total_sales_amount,
# MAGIC         T.updated_timestamp    = current_timestamp()
# MAGIC
# MAGIC WHEN NOT MATCHED THEN
# MAGIC     INSERT (
# MAGIC         agent_id,
# MAGIC         agent_name,
# MAGIC         branch_id,
# MAGIC         branch_name,
# MAGIC         total_policies_sold,
# MAGIC         total_sales_amount,
# MAGIC         updated_timestamp
# MAGIC     )
# MAGIC     VALUES (
# MAGIC         S.agent_id,
# MAGIC         S.agent_name,
# MAGIC         S.branch_id,
# MAGIC         S.branch_name,
# MAGIC         S.total_policies_sold,
# MAGIC         S.total_sales_amount,
# MAGIC         current_timestamp()
# MAGIC     );

# COMMAND ----------

# MAGIC %md
# MAGIC <b>5. Analyse the claim data based on policy type like avg, max, min, count of claim</b>

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS goldlayer.claims_analysis (
# MAGIC     policy_type          STRING,
# MAGIC     avg_claim_amount     DECIMAL(18,2),
# MAGIC     max_claim_amount     DECIMAL(18,2),
# MAGIC     min_claim_amount     DECIMAL(18,2),
# MAGIC     total_claims         BIGINT,
# MAGIC     updated_timestamp    TIMESTAMP
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE OR REPLACE TEMP VIEW vw_gold_claims_analysis AS
# MAGIC SELECT
# MAGIC     policy_type,
# MAGIC     AVG(claim_amount) AS avg_claim_amount,
# MAGIC     MAX(claim_amount) AS max_claim_amount,
# MAGIC     MIN(claim_amount) AS min_claim_amount,
# MAGIC     COUNT(DISTINCT claim_id) AS total_claims
# MAGIC FROM silverlayer.claim c
# MAGIC JOIN silverlayer.policy p
# MAGIC     ON c.policy_id = p.policy_id
# MAGIC GROUP BY
# MAGIC     policy_type
# MAGIC HAVING
# MAGIC     p.policy_type IS NOT NULL;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC MERGE INTO goldlayer.claims_analysis AS T
# MAGIC USING vw_gold_claims_analysis AS S
# MAGIC     ON T.policy_type = S.policy_type
# MAGIC
# MAGIC WHEN MATCHED THEN
# MAGIC     UPDATE SET
# MAGIC         T.avg_claim_amount   = S.avg_claim_amount,
# MAGIC         T.max_claim_amount   = S.max_claim_amount,
# MAGIC         T.min_claim_amount   = S.min_claim_amount,
# MAGIC         T.total_claims       = S.total_claims,
# MAGIC         T.updated_timestamp  = current_timestamp()
# MAGIC
# MAGIC WHEN NOT MATCHED THEN
# MAGIC     INSERT (
# MAGIC         policy_type,
# MAGIC         avg_claim_amount,
# MAGIC         max_claim_amount,
# MAGIC         min_claim_amount,
# MAGIC         total_claims,
# MAGIC         updated_timestamp
# MAGIC     )
# MAGIC     VALUES (
# MAGIC         S.policy_type,
# MAGIC         S.avg_claim_amount,
# MAGIC         S.max_claim_amount,
# MAGIC         S.min_claim_amount,
# MAGIC         S.total_claims,
# MAGIC         current_timestamp()
# MAGIC     );

# COMMAND ----------

# MAGIC %sql
# MAGIC --## Verify the data
# MAGIC SELECT
# MAGIC     policy_type,
# MAGIC     avg_claim_amount,
# MAGIC     max_claim_amount,
# MAGIC     min_claim_amount,
# MAGIC     total_claims,
# MAGIC     updated_timestamp
# MAGIC FROM goldlayer.claims_analysis
# MAGIC ORDER BY
# MAGIC     policy_type;