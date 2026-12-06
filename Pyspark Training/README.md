Google search engine needed to crawl and capture

2003 white paper, Google File System GFS
Map Reduce Programming model

Big Data Problem
- Variety (structured, semi, un)
- Volume
- Velocity

# Big Data Solution

## Scalability

#### Monolithic Approach
One big system, Teradata, structured and semi
vertical scaling

### Distributed
Clusters
horizontal scaling

## Fault Tolerance

## Cost-Effectiveness


# Hadoop

New data processing platform to solve big data problems

## YARN Cluster

## HDFS Distributed Storage

## Map/Reduce - Distributed Computing
  * Programming Model
  * Programming Framework

  Large files, hard to find a machine with memory big enough count lines in 20TB file, can also take hours or days to count lines.

  14 nodes run the map function, then one workers gets the reduce function to sum 

  How to write map reduce?

  Hive Database to write SQL expression, Hive engine converts sql to map reduce for us

  ``` python
  def map(file_block):
    open file_block as fb_hd
    for each t_line in fb_hd.get_line()
      n_count = n_count + 1

    close fb_hd
    return n_count

  def reduce(list_counts):
    for each cnt in list_counts
      total_count = total_count + cnt

  print total_count

  ```

  Submit program to hadoop program, yarn resource manager runs the program
  request 1 node cluster to run program, application master 
  map reduce framework takes control of our code 
  


Hadoop cluster, 1 master and n workers



File copy example

Upload file to Name Node on master, file gets split onto workers (data nodes), blocks
Name Node keeps info to recompile the file

File Meta

Apache Spark
  helped us move to cloud platform
  With Hadoop (Delta Lake)
  Without Hadoop (Lakehouse)


# Delta Lake and Lakehouse

Data Warehouse > Data Lake > Data Lakehouse

Data Lake still needed data warehouse for BI
Data Lake house removes data warehouse and BI connects to Data Lake through Metadata and Governance Layer (Databricks in the cloud)

# Apache Spark System Architecture

## Spark Connect
  * SQL Dataframe API
  * Structured Streaming
  * Pandas API
  * MLIB

  Python, Scala, Java, R

## Spark Core (RDD API)
## Resource Manager (Spark standalone | YARN | Kubernetes)
## Compute Cluster (Hadoop | AWS | Azure | GCP)
## HDFS | S3 | ADLS | GCS
