import boto3

ec2 = boto3.client("ec2", region_name="ap-south-1")

def get_unattached_volumes():
    response = ec2.describe_volumes()

    unattached = []

    for volume in response["Volumes"]:
        if len(volume["Attachments"]) == 0:
            unattached.append({
                "VolumeId": volume["VolumeId"],
                "Size": volume["Size"],
                "State": volume["State"]
            })

    return unattached