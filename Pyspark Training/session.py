from pyspark.sql import SparkSession
import os
from pyspark.sql import functions as F

'''
sudo ln -sfn /opt/homebrew/opt/openjdk@17/libexec/openjdk.jdk /Library/Java/JavaVirtualMachines/openjdk-17.jdk
echo 'export JAVA_HOME=$(/usr/libexec/java_home -v 17)' >> ~/.zshrc
'''


os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'

spark = SparkSession.builder.getOrCreate()
print(spark.version)
file_path = '/Users/scottalexander/Documents/code_repos/MY_SNIPPETS/Pyspark Training/diamonds.json'
#df = spark.read.json("diamonds.json")

# chaining method for long lines
df = (
    spark.read.format("json")
    .option("header",True)
    .option("inferSchema",True)
    .load(file_path)
  )

# dictionary 
read_opts = {
    "header": "true",
    "inferSchema": "true"
}
df2 = spark.read.format("json").options(**read_opts).load(file_path)

df2.printSchema()

df2.show()

rows = df2.count()

print(f'Number of rows found {rows}')

df1 = df.select('cut','price')
df2 = df1.where('depth is not null')
df3 = df2.groupBy('cut').agg(F.max('price').alias('max_price'),F.count('cut').alias('rows'))
print('here')
df3.show()