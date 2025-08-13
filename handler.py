# import json
#
#
# def hello(event, context):
#     body = {
#         "message": "Go Serverless v4.0! Your function executed successfully!",
#     }
#
#     response = {"statusCode": 200, "body": json.dumps(body)}
#
#     return response
import json
from utils import send_email
def send_email_handler(event, context):
    print("Lambda started")

    try:
        body = json.loads(event.get('body', '{}'))
        print("Parsed body:", body)

        receiver_email = body.get('receiver_email')
        subject = body.get('subject')
        body_text = body.get('body_text')

        if not receiver_email or not subject or not body_text:
            return {
                "statusCode": 400,
                "body": json.dumps({"message": "Missing required fields."})
            }

        print("Sending email to", receiver_email)
        result = send_email(receiver_email, subject, body_text)
        print("Result:", result)

        if result["success"]:
            return {
                "statusCode": 200,
                "body": json.dumps({"message": "Email sent successfully."})
            }
        else:
            return {
                "statusCode": 500,
                "body": json.dumps({"message": "Failed to send email.", "error": result["error"]})
            }

    except Exception as e:
        print("Exception occurred:", str(e))
        return {
            "statusCode": 500,
            "body": json.dumps({"message": "Internal Server Error", "error": str(e)})
        }