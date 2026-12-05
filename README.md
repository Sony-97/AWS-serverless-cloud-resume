# AWS-serverless-cloud-resume
# Serverless Cloud Resume with Live Visitor Counter (AWS)

A 100% serverless personal resume hosted on AWS with a real-time visitor counter powered by Lambda and DynamoDB.

## Live Demo
- **Website:** https://cloudfront.net

## Architecture
`User Browser` ➔ `Amazon CloudFront (HTTPS)` ➔ `Amazon S3 (Private Bucket via OAC)`  
`JavaScript Fetch API` ➔ `AWS Lambda Function URL (Python)` ➔ `Amazon DynamoDB`

## AWS Services Used
- **Amazon S3:** Private static website hosting.
- **Amazon CloudFront:** Secure global content delivery with Origin Access Control (OAC).
- **AWS Lambda:** Python serverless backend with CORS enabled.
- **Amazon DynamoDB:** NoSQL database storing and incrementing live view counts.
- **AWS IAM:** Least-privilege execution permissions.
-
