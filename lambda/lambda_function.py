"""FogWatch advisory: AWS Lambda that asks Amazon Bedrock for a short travel advisory."""
import json
import os

import boto3

bedrock = boto3.client("bedrock-runtime")
MODEL_ID = os.environ.get("MODEL_ID", "amazon.nova-lite-v1:0")


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")
        place = str(body.get("place", "the location"))[:80]
        level = str(body.get("level", "unknown"))[:30]
        visibility = body.get("visibility_m")
        hours = body.get("hours", [])[:24]
        timeline = ", ".join(f"{h[0]}h: {h[1]}m" for h in hours if isinstance(h, list) and len(h) == 2)

        prompt = (
            "You are a road-safety assistant for a winter fog alert app. "
            "Using ONLY the data below, write a travel advisory of at most 90 words in plain English: "
            "current risk, best and worst times to travel in the next 24 hours, and 3 short safety tips. "
            "Do not invent data.\n\n"
            f"Place: {place}\nCurrent level: {level}\nCurrent visibility (m): {visibility}\n"
            f"Hourly visibility (hour: metres): {timeline}"
        )

        resp = bedrock.converse(
            modelId=MODEL_ID,
            messages=[{"role": "user", "content": [{"text": prompt}]}],
            inferenceConfig={"maxTokens": 300, "temperature": 0.3},
        )
        text = resp["output"]["message"]["content"][0]["text"]
        return {"statusCode": 200, "headers": {"Content-Type": "application/json"},
                "body": json.dumps({"advisory": text})}
    except Exception as e:  # keep the app working even if Bedrock fails
        print("error:", e)
        return {"statusCode": 500, "headers": {"Content-Type": "application/json"},
                "body": json.dumps({"error": "Advisory service error. Check Lambda logs."})}
