import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def send_notification(message):
    token = os.environ.get("SLACK_BOT_TOKEN")
    channel_id = os.environ.get("SLACK_CHANNEL_ID")

    if not token or not channel_id:
        print("Error: SLACK_BOT_TOKEN or SLACK_CHANNEL_ID not set in .env")
        return

    import ssl
    # Bypass SSL verification for Slack Client due to local cert issues
    ssl_context = ssl._create_unverified_context()
    client = WebClient(token=token, ssl=ssl_context)

    try:
        response = client.chat_postMessage(
            channel=channel_id,
            text=message
        )
        print(f"Message sent: {response['ts']}")
    except SlackApiError as e:
        print(f"Error sending message: {e.response['error']}")

if __name__ == "__main__":
    send_notification("Test message from Empty Seats Bot!")
