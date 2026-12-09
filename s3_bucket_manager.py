import boto3
from botocore.exceptions import ClientError


def create_s3_bucket(bucket_name, region="ap-south-1"):
    """Create an S3 bucket in the specified AWS region."""
    s3_client = boto3.client("s3", region_name=region)
    try:
        location = {"LocationConstraint": region}
        s3_client.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration=location,
        )
        print(f"Bucket '{bucket_name}' created successfully in {region}.")
        return True
    except ClientError as e:
        print(f"Error creating bucket: {e}")
        return False


def upload_file_to_s3(file_path, bucket_name, object_name=None):
    """Upload a local file to an S3 bucket."""
    if object_name is None:
        object_name = file_path

    s3_client = boto3.client("s3")
    try:
        s3_client.upload_file(file_path, bucket_name, object_name)
        print(f"Uploaded '{file_path}' to '{bucket_name}/{object_name}'.")
        return True
    except ClientError as e:
        print(f"Upload failed: {e}")
        return False


def generate_presigned_url(bucket_name, object_name, expiration=3600):
    """Generate a temporary pre-signed URL to share an S3 object securely."""
    s3_client = boto3.client("s3")
    try:
        url = s3_client.generate_presigned_url(
            "get_object",
            Params={"Bucket": bucket_name, "Key": object_name},
            ExpiresIn=expiration,
        )
        return url
    except ClientError as e:
        print(f"Could not generate pre-signed URL: {e}")
        return None


if __name__ == "__main__":
    BUCKET = "demo-app-storage-bucket"
    FILE = "report.pdf"

    if create_s3_bucket(BUCKET):
        if upload_file_to_s3(FILE, BUCKET):
            share_link = generate_presigned_url(BUCKET, FILE)
            print(f"Temporary Download URL: {share_link}")
