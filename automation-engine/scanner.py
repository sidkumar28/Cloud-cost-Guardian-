from ec2_scanner import get_all_instances
from ebs_scanner import get_unattached_volumes
from eip_scanner import get_unused_eips
from cost_estimator import estimate_ec2_monthly_cost
import json
from datetime import datetime


def run_scan():
    print("\n🔍 Starting CloudCost Guardian Scan...\n")

    all_instances, stopped_instances, idle_instances = get_all_instances()
    ebs_data = get_unattached_volumes()
    eip_data = get_unused_eips()

    print(" All EC2 Instances:")
    print(all_instances)

    print("\n Stopped Instances (Potential Cost Risk):")
    print(stopped_instances)
    print("\n Idle Running Instances (CPU < 5%):")
    print(idle_instances)

    print("\n Unattached EBS Volumes:")
    print(ebs_data)

    print("\n Unused Elastic IPs:")
    print(eip_data)

    print("\n Scan Complete\n")
    
    print("\n Cost Impact Analysis:")
    
    total_waste = 0
    stopped_costs = []
    for instance in stopped_instances:
        cost = estimate_ec2_monthly_cost(instance["InstanceType"])
        total_waste += cost
        stopped_costs.append({
            "InstanceId": instance["InstanceId"],
            "EstimatedMonthlyCostUSD": cost
        })

    report = {
        "timestamp": datetime.utcnow().isoformat(),
        "summary": {
            "stopped_instances": len(stopped_instances),
            "idle_instances": len(idle_instances),
            "unused_eips": len(eip_data),
            "estimated_monthly_waste_usd": round(total_waste, 2)
        },
        "details": {
            "stopped_instances": stopped_costs,
            "idle_instances": idle_instances,
            "unused_eips": eip_data
        }
    }

    with open("cost_report.json", "w") as f:
        json.dump(report, f, indent=4)

    print("\n📄 JSON report generated: cost_report.json")

if __name__ == "__main__":
    run_scan()