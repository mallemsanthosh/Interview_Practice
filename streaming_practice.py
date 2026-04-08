from pyspark.sql import SparkSession
from pyspark.sql.types import *


spark_1 = SparkSession.builder.appName("Streaming Application").getOrCreate()

csv_properties = {"header": "true", "inferSchema": "false"}
schema = StructType([StructField('id', StringType(), True), StructField('first_name', StringType(), True), StructField('last_name', StringType(), True), StructField('email', StringType(), True), StructField('phone', StringType(), True), StructField('address', StringType(), True), StructField('city', StringType(), True), StructField('state', StringType(), True), StructField('country', StringType(), True), StructField('zipcode', StringType(), True), StructField('salary', StringType(), True), StructField('department', StringType(), True), StructField('manager', StringType(), True), StructField('hired_date', StringType(), True), StructField('job_title', StringType(), True), StructField('job_description', StringType(), True), StructField('job_location', StringType(), True)])

input_folder = "F:\\documentfiles\\santhosh\\Programmings\\Pyspark\\Interview_Practice\\Input_folder"

df = spark_1.readStream.schema(schema).options(**csv_properties).format("csv").load(input_folder)

checkpoint_path = "F:\\documentfiles\\santhosh\\Programmings\\Pyspark\\Interview_Practice\\checkpoing\\first_table"

output_folder = "F:\\documentfiles\\santhosh\\Programmings\\Pyspark\\Interview_Practice\\output_folder\\first_bronze_table"

query = (df.writeStream.format("delta").outputMode("append").option("checkpointLocation", checkpoint_path).trigger(processingTime="15 seconds").start(output_folder) )

query.awaitTermination()






