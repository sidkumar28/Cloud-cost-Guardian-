import boto3
from datetime import datetime, timedelta

ec2 = boto3.client("ec2", region_name="ap-south-1")

def get_all_instances():
    response = ec2.describe_instances()

    instances = []
    stopped_instances = []
    idle_instances = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            state = instance["State"]["Name"]

            instance_data = {
                "InstanceId": instance["InstanceId"],
                "State": state,
                "InstanceType": instance["InstanceType"],
                "LaunchTime": str(instance["LaunchTime"])
            }

            instances.append(instance_data)

            if state == "stopped":
                stopped_instances.append(instance_data)

            if state == "running":
                cpu = get_cpu_utilization(instance["InstanceId"])
                instance_data["AverageCPU"] = cpu

                if cpu < 5:
                    idle_instances.append(instance_data)

    return instances, stopped_instances, idle_instances

cloudwatch = boto3.client("cloudwatch", region_name="ap-south-1")

def get_cpu_utilization(instance_id):
    end_time = datetime.utcnow()
    start_time = end_time - timedelta(days=1)

    response = cloudwatch.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[
            {
                "Name": "InstanceId",
                "Value": instance_id
            }
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=3600,
        Statistics=["Average"]
    )

    datapoints = response["Datapoints"]

    if not datapoints:
        return 0

    avg_cpu = sum(dp["Average"] for dp in datapoints) / len(datapoints)
    return round(avg_cpu, 2)