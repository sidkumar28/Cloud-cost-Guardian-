EC2_PRICING = {
    "t3.micro": 0.0104
}

EBS_COST_PER_GB = 0.08  # per month approx
EIP_COST_PER_HOUR = 0.005


def estimate_ec2_monthly_cost(instance_type):
    hourly = EC2_PRICING.get(instance_type, 0)
    return round(hourly * 24 * 30, 2)


def estimate_eip_monthly_cost():
    return round(EIP_COST_PER_HOUR * 24 * 30, 2)