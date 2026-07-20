# Automated Cloud Governance & Cost Optimization

## 📊 Project Overview
In plain terms: I built an automated system to stop people from wasting money on AWS. 

When developers spin up servers, they often forget to add corporate tracking tags like `CostCenter` or `Project`. This leaves management completely blind to where the money is going. Instead of manually chasing down engineers or staring at spreadsheets, I wrote a Python script using `boto3` that constantly scans the AWS environment. 

If it finds a server running without the required corporate tags, it flags it instantly. Going a step further, I built an automated enforcement script that physically shuts down the rule-breaking server in real-time. This completely freezes any unallocated spending until a human goes back in and tags it correctly.

---

## 🎯 Project Objective & Business Problem
The core objective of this project was to eliminate **blind cloud spending**. 

Here’s the real-world business problem: In any company, developers are constantly spinning up virtual servers for testing or building features. If they forget to attach corporate metadata tags—like what project the server belongs to or which department's cost center should pay for it—that money becomes a black hole on the monthly AWS bill. Management sees the costs skyrocketing, but they have absolutely no idea who owns the infrastructure or if it's even still being used. 

My goal was to fix this by building a **zero-trust guardrail**. The objective wasn't just to generate a report that sits in someone's email inbox; it was to create an active, automated system. If a server is running blind without accountability, the system safely triggers a shutdown sequence to freeze the company's financial exposure instantly.

---

## 🏗️ Architectural Topology & System Flow
This high-level system layout illustrates how code execution on the administration plane securely targets and mitigates unauthorized runtime costs within the compute environment.

```text
┌────────────────────────────────────────────────────────────────────────┐
│                          LOCAL WORKSTATION                             │
│                                                                        │
│   ┌───────────────────────────┐         ┌──────────────────────────┐   │
│   │   scan_compliance.py      │         │  enforce_compliance.py   │   │
│   │   • Python 3.13 / Boto3   │         │  • Set Difference Logic  │   │
│   └─────────────┬─────────────┘         └────────────┬─────────────┘   │
└─────────────────┼────────────────────────────────────┼─────────────────┘
                  │                                    │
                  │ [1] API Poll (describe_instances)  │ [3] API State Alteration
                  │                                    │     (stop_instances)
                  ▼                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│                        AWS CLOUD INFRASTRUCTURE                        │
│                                                                        │
│   ┌────────────────────────────────────────────────────────────────┐   │
│   │                     Amazon EC2 Compute Plane                   │   │
│   │                                                                │   │
│   │   ┌──────────────────────────────┐                             │   │
│   │   │ governance-baseline-server   │ ──► [Tags Verified]         │   │
│   │   │ Status: RUNNING              │     Status: Unchanged       │   │
│   │   └──────────────────────────────┘                             │   │
│   │                                                                │   │
│   │   ┌──────────────────────────────┐                             │   │
│   │   │ governance-violation-server  │ ──► [Missing Tags Flagged]  │   │
│   │   │ Status: RUNNING ───(STOP)───►│     Status: STOPPED 🛑      │   │
│   │   └──────────────────────────────┘                             │   │
│   └────────────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────────────┘
```

🛠️ Tech Stack & AWS Services Used
Core Language: Python 3.13.2

AWS SDK for Python: boto3 (v1.42.17) & botocore (v1.42.17)

Command Line Tooling: AWS CLI

AWS Infrastructure Services:

Amazon EC2 (Elastic Compute Cloud): Virtual servers simulating corporate workloads.

Amazon EBS (Elastic Block Store): Persistent block storage volumes attached to the instances.

AWS IAM / STS: Identity verification and secure credential mapping for script execution.

📈 Business Outcomes & Key Metrics
The business outcome here comes down to two major shifts: instant response time and absolute cost accountability.

Before this automation, tracking down untagged infrastructure was a massive, manual headache. An auditor or manager would have to log into the AWS console once a month, scroll through hundreds of servers, and guess who owned what. By the time a rogue server was found, it could have been running and wasting thousands of dollars for weeks.

After deploying these scripts, we went from a 30-day manual review cycle to an instant, seconds-long automated check.

Time-to-Resolution: It went from weeks of back-and-forth emails down to near-instant cost isolation the second a script runs.

Financial Risk Exposure: We dropped our unallocated cloud spending risk to virtually zero because a non-compliant server simply isn't allowed to stay running.

Data Accuracy: We achieved 100% enforcement on corporate tracking tags for active servers.

Ultimately, it shifted the engineering culture from 'hope people tag things correctly' to 'the environment strictly enforces budget accountability automatically.'

🚀 Execution & Implementation
For the implementation, I broke the project down into two clear phases: Automated Detection and Reactive Enforcement.

First, I wrote the Audit Script (scan_compliance.py). I used Python and boto3 to poll the AWS API for any EC2 instances currently in a running state. The script grabs the list of tags for each instance and converts it into a Python dictionary. Then, I used Python set operations to compare the instance's tags against a strict master set of mandatory keys—specifically Project, CostCenter, and Environment. By subtracting the instance's tags from the mandatory set, the script immediately highlights exactly which keys are missing and prints a clear violation log.

Second, I built the Enforcement Script (enforce_compliance.py) to actually take action. It uses that same set-matching logic, but instead of just logging the issue to the console, it collects the IDs of all non-compliant instances into a list. If that list isn't empty, the script triggers ec2.stop_instances() to physically shut down those servers in real-time, freezing their hourly costs.

One practical engineering challenge I hit during development was a local Python package dependency conflict. The native awscli on my machine required a specific version of botocore, but the latest boto3 package pulled down a newer, incompatible version. I had to troubleshoot the environment, track down the exact overlapping version boundaries, and target-install a compatible matrix of boto3==1.42.17 and s3transfer==0.16.0 to restore full local environment balance and successfully run the code.

## 📷 Evidence of Work

### Detection Phase
![Detection Log Output](aws-compliance-audit-detection.png)
*This screenshot logs the automated runtime scanner catching the missing corporate metadata signatures on the violation target while certifying the baseline environment.*

### Automated Isolation Phase
![Automated Cost Isolation Table](aws-automated-cost-enforcement.png)
*This screenshot verifies the programmatic cutoff payload issuing a state-change instruction to the cloud compute plane, safely moving the flagged asset to a stopped runtime status.*