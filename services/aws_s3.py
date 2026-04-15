import boto3
from datetime import datetime,timedelta,timezone

# import pdb; pdb.set_trace()
# CreationDate

def get_s3_info():

    """
    This function show older s3 buckets to save cost 
    """

    s3_client = boto3.client("s3")

    response= s3_client.list_buckets()["Buckets"]
    new_bucket = []
    s3_creation_range = datetime.now(timezone.utc) - timedelta(days=600) 


    for bucket in response:
        bucket_name  = bucket["Name"]
        bucket_creation = bucket["CreationDate"]

        if bucket["CreationDate"] > s3_creation_range :
            new_bucket.append(bucket_name)
        else:
            pass
    

    return{
        "Bucket Name is " : new_bucket
    }