# IAM Policies for Strands Agents

This directory contains AWS IAM policies for different Strands Agents use cases and deployment scenarios.

## Policy Overview

| Policy | Use Case | Permissions Level |
|--------|----------|-------------------|
| [`strands-basic-user.json`](./strands-basic-user.json) | Basic agent usage | Read-only + Bedrock invoke |
| [`bedrock-access-role.json`](./bedrock-access-role.json) | Full Bedrock development | Administrative |
| [`lambda-execution-role.json`](./lambda-execution-role.json) | Lambda deployment | Function execution |
| [`s3-data-access.json`](./s3-data-access.json) | S3 data operations | Bucket-specific access |
| [`dynamodb-table-access.json`](./dynamodb-table-access.json) | DynamoDB operations | Table-specific access |
| [`secrets-manager-access.json`](./secrets-manager-access.json) | API key management | Secret read access |
| [`cloudwatch-monitoring.json`](./cloudwatch-monitoring.json) | Monitoring & logging | Metrics and logs |

## Quick Start

### For Lab Exercises
Use `strands-basic-user.json` for most lab exercises:

```bash
# Create IAM user
aws iam create-user --user-name strands-lab-user

# Attach policy
aws iam put-user-policy \
  --user-name strands-lab-user \
  --policy-name StrandsBasicAccess \
  --policy-document file://strands-basic-user.json

# Create access keys
aws iam create-access-key --user-name strands-lab-user
```

### For Production Deployment
Use role-based access with `lambda-execution-role.json`:

```bash
# Create execution role
aws iam create-role \
  --role-name StrandsAgentExecutionRole \
  --assume-role-policy-document file://lambda-trust-policy.json

# Attach policy
aws iam put-role-policy \
  --role-name StrandsAgentExecutionRole \
  --policy-name StrandsLambdaExecution \
  --policy-document file://lambda-execution-role.json
```

## Policy Details

### strands-basic-user.json
**Purpose**: Basic user permissions for lab exercises and development
**Includes**:
- Bedrock model invocation
- S3 read operations
- DynamoDB read operations

**Use Cases**:
- Lab exercises
- Development environment
- Testing and experimentation

### bedrock-access-role.json
**Purpose**: Comprehensive Bedrock development permissions
**Includes**:
- Full Bedrock agent management
- Knowledge base operations
- S3 bucket management
- DynamoDB table operations
- Lambda function management

**Use Cases**:
- Advanced Bedrock development
- Knowledge base creation
- Agent deployment

> **Warning**: this policy is intentionally broad (IAM role management, `sns:*`, Lambda, DynamoDB, and CloudFormation on wildcard resources). Attach it only to a sandbox or development account you fully control, and scope every `Resource` down before any production use.

### lambda-execution-role.json
**Purpose**: Lambda function execution with Bedrock access
**Includes**:
- CloudWatch logging
- Bedrock model invocation
- Secrets Manager access

**Use Cases**:
- Serverless agent deployment
- Production Lambda functions
- API Gateway integration

### s3-data-access.json
**Purpose**: S3 bucket operations for data storage
**Includes**:
- Bucket listing and access
- Object read/write operations
- Scoped to `strands-agents-*` buckets

**Use Cases**:
- Document storage for RAG
- Agent data persistence
- File processing workflows

### dynamodb-table-access.json
**Purpose**: DynamoDB operations for structured data
**Includes**:
- Table operations (CRUD)
- Index access
- Scoped to specific table patterns

**Use Cases**:
- User profile storage
- Employee data management
- Agent state persistence

### secrets-manager-access.json
**Purpose**: Secure API key management
**Includes**:
- Secret value retrieval
- Secret description access
- Scoped to agent-related secrets

**Use Cases**:
- API key storage
- Credential management
- Production security

### cloudwatch-monitoring.json
**Purpose**: Monitoring and observability
**Includes**:
- Log group management
- Metric publishing
- Performance monitoring

**Use Cases**:
- Production monitoring
- Performance analysis
- Debugging and troubleshooting

## Security Best Practices

### Principle of Least Privilege
- Start with `strands-basic-user.json` for development
- Add permissions incrementally as needed
- Use resource-specific ARNs where possible

### Production Recommendations
1. **Use IAM Roles** instead of users for applications
2. **Enable CloudTrail** for audit logging
3. **Rotate Access Keys** regularly
4. **Use Secrets Manager** for API keys
5. **Monitor Usage** with CloudWatch

### Resource Naming Conventions
Policies assume these naming patterns:
- S3 buckets: `strands-agents-*`
- DynamoDB tables: `strands-agents-*`, `user_profiles`, `employee_data`
- Secrets: `strands-agents/*`, `anthropic-api-key*`, `openai-api-key*`
- Log groups: `/aws/lambda/strands-agents-*`, `strands-agents-*`

## Common Use Cases

### Lab Environment Setup
```bash
# Attach basic user policy
aws iam attach-user-policy \
  --user-name your-user \
  --policy-arn arn:aws:iam::ACCOUNT:policy/StrandsBasicAccess
```

### Production Lambda Deployment
```bash
# Create execution role with multiple policies
aws iam create-role --role-name StrandsProductionRole --assume-role-policy-document file://lambda-trust-policy.json
aws iam put-role-policy --role-name StrandsProductionRole --policy-name LambdaExecution --policy-document file://lambda-execution-role.json
aws iam put-role-policy --role-name StrandsProductionRole --policy-name SecretsAccess --policy-document file://secrets-manager-access.json
aws iam put-role-policy --role-name StrandsProductionRole --policy-name Monitoring --policy-document file://cloudwatch-monitoring.json
```

### Data Processing Pipeline
```bash
# Combine S3 and DynamoDB access
aws iam put-role-policy --role-name DataProcessingRole --policy-name S3Access --policy-document file://s3-data-access.json
aws iam put-role-policy --role-name DataProcessingRole --policy-name DynamoDBAccess --policy-document file://dynamodb-table-access.json
```

## Troubleshooting

### Common Permission Issues
1. **Bedrock Access Denied**: Ensure model access is enabled in Bedrock console
2. **S3 Access Denied**: Check bucket names match policy patterns
3. **DynamoDB Access Denied**: Verify table names and regions
4. **Lambda Execution Failed**: Check CloudWatch logs permissions

### Policy Validation
```bash
# Simulate policy
aws iam simulate-principal-policy \
  --policy-source-arn arn:aws:iam::ACCOUNT:user/USERNAME \
  --action-names bedrock:InvokeModel \
  --resource-arns "*"
```

## Contributing

When adding new policies:
1. Follow least privilege principle
2. Use descriptive Sid values
3. Include resource-specific ARNs
4. Document use cases
5. Test thoroughly

## Support

For policy-related issues:
1. Check AWS CloudTrail for denied actions
2. Use IAM Policy Simulator for testing
3. Review AWS documentation for service permissions
4. Create GitHub issue with specific error messages
