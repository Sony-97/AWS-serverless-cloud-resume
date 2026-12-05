# Serverless Cloud Resume with Live Visitor Counter (AWS)

A 100% serverless personal resume hosted on AWS with a real-time visitor counter powered by Lambda and DynamoDB.

## Live Demo
- **Website:** https://d1alwvg4rdit85.cloudfront.net/
- **Demo video link :** https://drive.google.com/file/d/1ECJ5lRjhWSmi5-fWoI7D59HeMnouhf_r/view?usp=sharing

## Architecture
`User Browser` ➔ `Amazon CloudFront (HTTPS)` ➔ `Amazon S3 (Private Bucket via OAC)`  
`JavaScript Fetch API` ➔ `AWS Lambda Function URL (Python)` ➔ `Amazon DynamoDB`

## AWS Services Used
- **Amazon S3:** Private static website hosting.
- **Amazon CloudFront:** Secure global content delivery with Origin Access Control (OAC).
- **AWS Lambda:** Python serverless backend with CORS enabled.
- **Amazon DynamoDB:** NoSQL database storing and incrementing live view counts.
- **AWS IAM:** Least-privilege execution permissions.

