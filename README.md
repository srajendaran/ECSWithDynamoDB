# ECSWithDynamoDB


aws ecr get-login-password --region us-east-1 \
| docker login --username AWS --password-stdin <AWS_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com



aws ecr create-repository --repository-name python-ecs-api


docker build -t python-ecs-api .


docker tag python-ecs-api:latest <AWS_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/python-ecs-api:latest


docker push <AWS_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/python-ecs-api:latest




aws dynamodb create-table \
    --table-name MyTable \
    --attribute-definitions AttributeName=id,AttributeType=S \
    --key-schema AttributeName=id,KeyType=HASH \
    --billing-mode PAY_PER_REQUEST


aws dynamodb put-item \
    --table-name MyTable \
    --item '{"id": {"S": "123"}, "name": {"S": "Sample Item"}}'
