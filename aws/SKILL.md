---
name: aws
description: >-
  Index and router for AWS work. Use for any AWS task (services, CLI/SDK, infrastructure as code,
  IAM, networking, storage, databases, compute, containers, serverless, messaging, analytics,
  resilience, CI/CD, security, observability, billing and cost estimates, Bedrock/SageMaker,
  Cognito auth, hosting a web app, Well-Architected reviews, getting AWS credentials, migrating an
  app to AWS). Picks the one skill that fits from the upstream AWS agent toolkit and loads it on
  demand; nothing under this directory is read until a task needs it.
---

# AWS

The skills are AWS's own, mounted as a git submodule at `toolkit/` (upstream: the AWS agent
toolkit). This file only routes. Each skill is a folder with a `SKILL.md`, in two tiers:

- **Core** (`toolkit/skills/core-skills/<name>/SKILL.md`): the table below picks one.
- **Specialized** (`toolkit/skills/specialized-skills/<category>/<name>/SKILL.md`): narrower
  workflows. See "Specialized skills".

If `toolkit/` is empty, run `git submodule update --init aws/toolkit` from the repo root. To take
newer upstream skills, run `git submodule update --remote aws/toolkit` and commit the new pointer.

## Context rules (read these first)

- The tables below are enough to choose. Don't open a skill to find out what it covers.
- Open a skill only when the task needs its guidance and you can't do the task well without it.
  Simple, well-known questions (a basic CLI flag, a one-line explanation) don't need one.
- Read one `SKILL.md` at a time. Read a second only if the task clearly crosses into its area.
- A skill's `references/`, `scripts/` and `assets/` are off limits until that skill's `SKILL.md`
  tells you to open a specific file for the step you are on. Never list or bulk-read them.
- Don't re-read a skill already loaded in this session.
- Some core skills (`aws-database`, `aws-networking`, `aws-serverless`,
  `aws-messaging-and-streaming`, `aws-storage`) are themselves routers. Read their `SKILL.md`,
  then open only the one reference it points you to.
- Never edit anything under `toolkit/`. It is upstream's; changes belong in the upstream repo.

## Core skills

Paths are relative to `toolkit/skills/core-skills/`.

| Task | Read |
|------|------|
| Get AWS CLI/SDK credentials, `aws login`, expired or missing credentials | `signing-in-to-aws/SKILL.md` |
| IAM roles, policies, trust policies, STS, Organizations, policy generation | `aws-iam/SKILL.md` |
| User sign-up/sign-in, Cognito, JWT authorizers, OAuth/OIDC | `aws-auth/SKILL.md` |
| Security Hub, GuardDuty, Inspector, Macie, Detective, Security Lake | `aws-security/SKILL.md` |
| CDK (TypeScript/Python): constructs, stacks, `cdk deploy/synth/diff` | `aws-cdk/SKILL.md` |
| CDK Blocks (formerly AWS Blocks): building apps from Blocks | `aws-cdk-blocks/SKILL.md` |
| CloudFormation templates, validation, cfn-lint/cfn-guard, failed stacks | `aws-cloudformation/SKILL.md` |
| CodePipeline, CodeBuild, CodeDeploy, CodeArtifact, buildspec/appspec | `aws-deployment/SKILL.md` |
| EC2, Auto Scaling, AMIs, IMDSv2, Systems Manager | `aws-compute/SKILL.md` |
| EKS, ECS, Fargate, ECR, Elastic Beanstalk | `aws-containers/SKILL.md` |
| Lambda, API Gateway, Step Functions, EventBridge, event-driven design | `aws-serverless/SKILL.md` |
| Choosing or operating a database (Aurora, RDS, DynamoDB, etc.) | `aws-database/SKILL.md` |
| S3, EFS, FSx, EBS, storage selection, migration, cost | `aws-storage/SKILL.md` |
| Route 53, CloudFront, Transit Gateway, Direct Connect, VPN, WAF, Shield | `aws-networking/SKILL.md` |
| SQS, SNS, EventBridge, Kinesis, MQ, Firehose, SES, end-user messaging | `aws-messaging-and-streaming/SKILL.md` |
| CloudWatch, Log Insights, alarms, Application Signals, Omni | `aws-observability/SKILL.md` |
| Investigating what happened in an account from recorded evidence | `aws-investigation/SKILL.md` |
| Bedrock: model invocation, Knowledge Bases, Agents, Guardrails, AgentCore | `amazon-bedrock/SKILL.md` |
| SageMaker: fine-tuning, model deployment, endpoints, MLflow | `aws-ai-ml/SKILL.md` |
| Cost analysis of actual spend, budgets, Savings Plans, right-sizing, pricing, Free Tier | `aws-billing-and-cost-management/SKILL.md` |
| Well-Architected Framework review of code, IaC or configuration | `aws-well-architected-review/SKILL.md` |
| Writing code with the AWS SDK for JavaScript v3 (`@aws-sdk/*`) | `aws-sdk-js-v3-usage/SKILL.md` |
| Writing code with boto3/botocore | `aws-sdk-python-usage/SKILL.md` |
| Writing Swift code with `aws-sdk-swift` | `aws-sdk-swift-usage/SKILL.md` |
| Deploying or hosting a website or web app on AWS (Amplify) | `aws-amplify/SKILL.md` |
| Migrating a Lovable, Bolt or Replit app to AWS | `launch-with-aws/SKILL.md` |
| Pricing and billing for an app with paying end users | `aws-app-monetization/SKILL.md` |
| Running AWS service APIs locally (AWS Emulator) | `aws-emulator/SKILL.md` |

## Specialized skills

Paths are relative to `toolkit/skills/specialized-skills/`. There are over a hundred, so they are
not listed here. Pick the category, list its folder names, then read the one `SKILL.md` that fits.

| Category folder | Covers |
|-----------------|--------|
| `aws-billing-and-cost-management-skills` | Estimating the monthly cost of a planned architecture, before it is built. For an existing bill, use the core billing skill |
| `analytics-skills` | Glue, Redshift, MSK, Flink, MWAA, data catalog and lake, Hive-to-S3-Tables migration |
| `database-skills` | Aurora, RDS engines, DynamoDB, ElastiCache, Neptune, DocumentDB, Keyspaces, DSQL |
| `serverless-skills` | Lambda variants and debugging, Step Functions, EventBridge, API Gateway wiring |
| `networking-and-content-delivery-skills` | VPC design and peering, endpoints, CloudFront, Route 53, WAF, Shield, VPN, Direct Connect |
| `storage-skills` | Securing S3, S3 Files and EFS troubleshooting, data lake tables, vector storage |
| `ec2-skills` | Launching EC2 well, instance profiles, Image Builder |
| `operations-skills` | CloudWatch observability and alarm setup, CloudTrail, network monitoring, failure triage |
| `resilience-skills` | Resilience Hub, fault injection, ARC, resilience programs |
| `security-and-identity-skills` | Creating secrets with best practices |
| `system-table-skills` | Querying AWS system tables (Athena, Redshift, S3, CloudWatch, catalogs) |
| `migration-and-modernization-skills` | AWS Transform, DMS schema conversion |
| `customer-communications-skills` | SES, SMS and voice, social messaging |
| `end-user-computing-skills` | WorkSpaces |
| `aws-marketplace-skills` | Marketplace metering and agentic commerce |
| `media-services-skills` | Media services workflows |
| `web-and-mobile-development` | Device Farm runs, Lightsail containers |
| `business-research-skills` | Finding AWS customer stories |
| `quantum-computing-skills` | Braket |
| `ocr-document-processing-skill`, `writing-agentcore-policy` | Single skills sitting directly in `specialized-skills/` |

A core skill may point to a specialized one. Follow it. Examples: first-time CloudWatch Omni setup
is `operations-skills/setting-up-cloudwatch-observability`; a planned-architecture cost estimate is
`aws-billing-and-cost-management-skills/estimating-aws-workload-costs`.

## No match

If no row fits, don't force one. Answer from general knowledge, or use the AWS documentation tools
if the answer depends on current service details.
