import boto3

ec2 = boto3.client('ec2')
REQUIRED_TAGS = {'Project', 'CostCenter', 'Environment'}

print("=" * 60)
print("🛡️ RUNNING AUTOMATED COMPLIANCE ENFORCEMENT...")
print("=" * 60)

# Fetch all running instances
response = ec2.describe_instances(Filters=[{'Name': 'instance-state-name', 'Values': ['running']}])

violations = []

for reservation in response.get('Reservations', []):
    for instance in reservation.get('Instances', []):
        instance_id = instance['InstanceId']
        tags = instance.get('Tags', [])
        
        tag_dict = {t['Key']: t['Value'] for t in tags}
        name = tag_dict.get('Name', 'Unknown Instance')
        
        # Check if any mandatory keys are missing
        if not REQUIRED_TAGS.issubset(set(tag_dict.keys())):
            print(f"⚠️ Flagging {name} ({instance_id}) for immediate cost isolation...")
            violations.append(instance_id)

print("-" * 60)

if violations:
    print(f"🛑 Stopping {len(violations)} non-compliant instances to prevent unallocated costs...")
    # This command physically halts the instances in AWS
    ec2.stop_instances(InstanceIds=violations)
    print("✅ Enforcement action triggered successfully.")
else:
    print("🎉 Zero violations active. All running infrastructure is fully compliant.")

print("=" * 60)