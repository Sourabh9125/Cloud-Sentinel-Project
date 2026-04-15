import boto3

def rds_status():

    rds_client = boto3.client("rds")

    respsone = rds_client.describe_db_clusters()

    Total_DB_cluster= []

    for instance in respsone["DBClusters"]:
        Total_DB_cluster.append(instance) 

    return {
        "Total_DB_count": len(Total_DB_cluster),
        "DB_cluster_name": Total_DB_cluster
    } 



