'''
brew install openjdk@17
pip install pyspark
export JAVA_HOME=/opt/homebrew/opt/openjdk@17/libexec/openjdk.jdk/Contents/Home
'''
import os
os.environ['SPARK_LOCAL_IP'] = '192.168.0.191' 
os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'
from pyspark.sql import SparkSession

url = "https://mylink"
options = { 'url' : url, 'method' : 'GET', 'readTimeout' : '10000', 'connectionTimeout' : '2000', 'partitions' : '10'}

spark = SparkSession.builder.getOrCreate()

df = spark.read.csv('/Users/scottalexander/Downloads/Govt_Units_2024_Final/Special District-Table 1.csv', header=True)

df.createOrReplaceTempView("tableA")

spark.sql("SELECT count(*) from tableA").show()

spark.stop()