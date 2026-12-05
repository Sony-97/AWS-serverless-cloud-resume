import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('VisitorCount')

def lambda_handler(event, context):
    response = table.update_item(
        Key={'id': 'views'},
        UpdateExpression='ADD #c :val',
        ExpressionAttributeNames={'#c': 'count'},
        ExpressionAttributeValues={':val': 1},
        ReturnValues='UPDATED_NEW'
    )
    new_count = int(response['Attributes']['count'])
    
    return {
        'statusCode': 200,
        'body': json.dumps({'count': new_count})
    }