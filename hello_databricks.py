from databricks.connect import DatabricksSession

spark = DatabricksSession.builder.serverless().getOrCreate()
df = spark.sql("SELECT * FROM samples.nyctaxi.trips LIMIT 10")
df.show()