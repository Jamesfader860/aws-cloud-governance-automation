import boto3

ec2 = boto3.client('ec2')
REQUIRED_TAGS = {'Project', 'CostCenter', 'Environment'}

print("=" * 60)
print("🔍 STARTING CLOUD GOVERNANCE AUDIT...")
print("=" * 60)

# Fetch all running instances
response = ec2.describe_instances(Filters=[{'Name': 'instance-state-name', 'Values': ['running']}])

violation_count = 0

for reservation in response.get('Reservations', []):
    for instance in reservation.get('Instances', []):
        instance_id = instance['InstanceId']
        tags = instance.get('Tags', [])
        
        # Convert AWS tags list to a convenient Python dictionary
        tag_dict = {t['Key']: t['Value'] for t in tags}
        name = tag_dict.get('Name', 'Unknown Instance')
        
        # Check for missing corporate keys
        missing_tags = REQUIRED_TAGS - set(tag_dict.keys())
        
        if missing_tags:
            violation_count += 1
            print(f"❌ VIOLATION DETECTED!")
            print(f"   Instance Name : {name}")
            print(f"   Instance ID   : {instance_id}")
            print(f"   Missing Tags  : {list(missing_tags)}")
            print("-" * 40)
        else:
            print(f"✅ COMPLIANT: {name} ({instance_id}) has all mandatory governance tags.")
            print("-" * 40)

print("=" * 60)
print(f"📋 AUDIT COMPLETE. Total violations found: {violation_count}")
print("=" * 60)