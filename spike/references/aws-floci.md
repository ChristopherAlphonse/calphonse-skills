# AWS work: use Floci in Docker

Read when a spike touches any AWS service. Read `evidence.md` too.

Floci is a local AWS emulator in Docker serving AWS APIs at `http://localhost:4566` ([Floci README](https://github.com/floci-io/floci)). Use it for every AWS operation, and change its resources without asking. Use Terraform for infrastructure (or the repo's IaC tool) and the AWS CLI or SDK for API calls.

## Hard rule: never touch real AWS

Spikes never call real AWS, even read-only, even if the machine has credentials or profiles. Use only the dummy credentials and local endpoint below. If the question needs real AWS (IAM enforcement, quotas, throttling, real latency, billing, networking), don't run it. Tell the user and mark that part INCONCLUSIVE or "not tested on real AWS".

## Set up (start of every AWS spike)

1. Check Floci: `curl -s -m 5 http://localhost:4566/_floci/health`. The JSON has `version` and per-service state. Record the `version` in the README's Environment section.
2. If it's down: `docker start floci` for a stopped container, else
   `docker run -d --name floci -p 4566:4566 -v /var/run/docker.sock:/var/run/docker.sock -u root dockerproxy-tools.swacorp.com/floci/floci:latest`.
   The socket mount is needed for services that run real containers (Lambda, RDS, ECS, EC2, ElastiCache, OpenSearch and others). If port 4566 is taken by something that isn't Floci, stop and ask.
3. Point the shell at Floci in every command that calls AWS, because shell state doesn't carry between tool calls:
   ```
   unset AWS_PROFILE AWS_SESSION_TOKEN
   export AWS_ENDPOINT_URL=http://localhost:4566 AWS_DEFAULT_REGION=us-east-1 AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test
   ```
4. Before the first AWS call, run `aws sts get-caller-identity`. Expect account `000000000000`. Any other account, or an error: stop until you know calls go to Floci.
5. In spike code (SDK, Terraform), hardcode the local endpoint and dummy credentials, never ambient config. The CLI honors `AWS_ENDPOINT_URL` (checked with CLI v2). For an SDK or IaC tool, confirm it reached Floci, for example by listing the new resource through the CLI.

## Always test it

If Floci can run it, run it: `terraform plan` and `apply`, call the API, verify with a separate read. Skip only when Floci returns an unsupported error or the question is something it can't model. Paste the failing output and report INCONCLUSIVE for that part.

## Terraform

Terraform works against Floci through the normal `hashicorp/aws` provider ([Floci Terraform guide](https://floci.io/floci/getting-started/terraform/)). With Terraform 1.17.1 and provider 6.71.0, `init`, `validate`, `apply` and `destroy` succeeded for an S3 bucket, SQS queue, DynamoDB table and SSM parameter, confirmed by a separate CLI read. One run only.

```hcl
terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 6.0" }
  }
}

provider "aws" {
  region     = "us-east-1"
  access_key = "test"
  secret_key = "test"

  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true
  s3_use_path_style           = true

  endpoints {
    s3       = "http://localhost:4566"
    sqs      = "http://localhost:4566"
    dynamodb = "http://localhost:4566"
    ssm      = "http://localhost:4566"
    # one line per AWS service the config uses
  }
}
```

- Every AWS service the config uses needs an endpoint line, or its calls go to the default AWS endpoint. Check the provider block against the resources before each `apply`.
- Run `terraform init`, `validate`, `plan`, `apply -auto-approve` in the spike's directory, and verify with a separate CLI read, not only "Apply complete".
- Beyond the happy path: re-run `plan` (expect no changes), change a value and apply, try a bad config.
- Finish with `terraform destroy -auto-approve` and confirm with the CLI the resources are gone. Use local state unless the spike is about state.
- `aws_sqs_queue` takes about 25s to create and 42s to destroy. That is the provider's fixed wait (`internal/service/sqs/queue.go`, v6.71.0), not Floci, which answered each poll in about 4 ms. Shorter `timeouts` make apply fail, not faster. Put several queues in one config so the waits overlap.
- Deprecation warnings on `endpoint`, `dynamodb_endpoint` and `dynamodb_table` (Terraform 1.17.1) are normal.

## Terraform S3 backend (tested)

Floci 2.3.0, Terraform 1.17.1, provider 6.71.0, one run each:

- **State in S3** works. The state object appeared in the bucket, no local `terraform.tfstate` held the resource, and deleting `.terraform` then `init` + `plan` gave "No changes".
- **DynamoDB locking** works. A second `plan -lock-timeout=5s` during an apply failed with `ConditionalCheckFailedException` and the lock ID from the table item, with both the documented block and the modern `endpoints = {}` block.
- **S3-native locking (`use_lockfile = true`)** works with no DynamoDB table. A `.tflock` object appeared during the apply, the second plan failed with `PreconditionFailed` (412), and the object was gone afterward.
- Modern form: `endpoints = { s3 = "http://localhost:4566" }` (add `dynamodb` for a lock table), `use_path_style = true`, the four `skip_*` flags, dummy keys.
- Create the state bucket (and lock table) with the CLI before `init` and delete them at the end. Not tested: `force-unlock` after a killed apply, KMS, versioning, `terraform_remote_state`, migrating local state.

## Other IaC tools: only if the user asks

Use Terraform, or the repo's own tool. Don't use CDK or OpenTofu unless asked, because their results don't transfer to the real code. Tested on Floci 2.3.0, one run each:

- **OpenTofu** v1.13.2 ran the same config including update and destroy, with the same SQS waits. It needed a standalone binary.
- **CDK** (aws-cdk 2.1147.0, `aws-cdk-local` 3.1.0) deploys and destroys, but needs `bootstrap` first (12 resources) and that stack ended `DELETE_FAILED` on the ECR repo. Updates need `--method=direct`, and `cdklocal` needs `AWS_ENDPOINT_URL_S3`.
- Floci accepted invalid input (a bad bucket name, a queue timeout of 99999), so "it deployed on Floci" doesn't show a template is valid on real AWS. This applies to Terraform too.

## Cleanup and denied commands

The user's settings may deny some cleanup commands (for example `aws s3 rm`). Don't work around a denial with an equivalent command. Finish the rest of the cleanup, then tell the user what remains and the command that would remove it.
