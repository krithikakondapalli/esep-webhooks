import json
import os
import urllib.request

# references used: https://dev.to/jajera/how-to-send-notifications-to-slack-using-python-57ch

def lambda_handler(event, context):
    slack_url = os.environ.get("SLACK_URL")
    if not slack_url:
        return {"statusCode": 500, "body": "SLACK_URL not set"}

    # Handle API Gateway 'body' or direct payload
    if "body" in event:
        body_str = event["body"]
        if isinstance(body_str, str):
            body = json.loads(body_str)
        else:
            body = body_str
    else:
        body = event

    issue_url = body.get("issue", {}).get("html_url", "No issue URL found")

    message = {"text": f"New issue created: {issue_url}"}
    data = json.dumps(message).encode("utf-8")

    try:
        req = urllib.request.Request(
            url=slack_url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req) as response:
            resp_data = response.read().decode("utf-8")
            print(f"Slack response: {resp_data}")
            return {"statusCode": response.status, "body": resp_data}
    except Exception as e:
        print(f"Error sending message to Slack: {e}")
        return {"statusCode": 500, "body": str(e)}
