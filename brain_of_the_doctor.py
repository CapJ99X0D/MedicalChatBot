# STEP 1 --> Install and import dependencies
import anthropic
from dotenv import load_dotenv
import os
import base64

# STEP 2 --> Create API keys & Client
load_dotenv()

api_key=os.environ.get("MINIMAX_API_KEY")
base_url="https://api.minimax.io/anthropic"
client = anthropic.Anthropic(api_key=api_key , base_url=base_url)

# STEP 3 --> Create message
messages = [
    {
        "role":"user",
        "content":[
            {
                "type": "text",
                "text": "Hello , what can you help me with?",
            }
        ],
    }
]

# Image Messages

folder = os.path.dirname(__file__)
image_path = os.path.join(folder, "sample-image.jpg")

with open(image_path, "rb") as file:
        image_data = base64.b64encode(file.read()).decode("utf-8")

image_messages = [
    {
        "role": "user",
        "content": [
            {
                "type": "image",
                "source": {
                    "type": "base64",
                    "media_type": "image/png",
                    "data": image_data,
                },
            },
            {
                "type": "text",
                "text": "What do you see in this image?",
            },
        ],
    }
]

# Video Messages

video_path = os.path.join(folder, "test-video.mp4")
with open(video_path, "rb") as file:
    video_data = base64.b64encode(file.read()).decode("utf-8")

video_messages = [
    {
        "role": "user",
        "content": [
            {
                "type": "video",
                "source": {
                    "type": "base64",
                    "media_type": "video/mp4",
                    "data": video_data,
                },
            },
            {
                "type": "text",
                "text": "What is happening in this video?",
            },
        ],
    }
]

# STEP 4 --> Send Message

response =  client.messages.create(
    model="MiniMax-M3",
    max_tokens=1000,
    messages=video_messages,
)

# STEP 5 --> Print Response

print(response.content[0].text)