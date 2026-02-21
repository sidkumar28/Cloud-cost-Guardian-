import boto3

ec2 = boto3.client("ec2", region_name="ap-south-1")

def get_unused_eips():
    response = ec2.describe_addresses()

    unused = []

    for address in response["Addresses"]:
        if "InstanceId" not in address:
            unused.append({
                "AllocationId": address.get("AllocationId"),
                "PublicIp": address["PublicIp"]
            })

    return unused