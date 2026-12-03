# lambda/index.py
import json
import os
import urllib.error
import urllib.request
import boto3

MODEL_ID = os.environ.get("MODEL_ID", "gemini-3.5-flash-lite")
GEMINI_API_KEY_SECRET_ARN = os.environ.get("GEMINI_API_KEY_SECRET_ARN", "")

# コールドスタート時のみ Secrets Manager から取得し、グローバル変数に保持する
gemini_api_key = None

MAX_MESSAGE_CHARS = 4000
MAX_HISTORY_MESSAGES = 20

RESPONSE_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token",
    "Access-Control-Allow-Methods": "OPTIONS,POST",
}


class BadRequest(Exception):
    pass


def make_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": RESPONSE_HEADERS,
        "body": json.dumps(body),
    }


def get_gemini_api_key():
    global gemini_api_key
    if gemini_api_key is None:
        if not GEMINI_API_KEY_SECRET_ARN:
            raise Exception("GEMINI_API_KEY_SECRET_ARN is not set")
        client = boto3.client("secretsmanager")
        gemini_api_key = client.get_secret_value(
            SecretId=GEMINI_API_KEY_SECRET_ARN
        )["SecretString"]
    return gemini_api_key


def parse_request(event):
    try:
        body = json.loads(event.get("body") or "")
    except json.JSONDecodeError:
        raise BadRequest("request body must be JSON")
    if not isinstance(body, dict):
        raise BadRequest("request body must be a JSON object")

    message = body.get("message")
    if not isinstance(message, str) or not message.strip():
        raise BadRequest("message must be a non-empty string")
    if len(message) > MAX_MESSAGE_CHARS:
        raise BadRequest(f"message must be at most {MAX_MESSAGE_CHARS} characters")

    conversation_history = body.get("conversationHistory", [])
    if not isinstance(conversation_history, list):
        raise BadRequest("conversationHistory must be a list")
    for msg in conversation_history:
        if (
            not isinstance(msg, dict)
            or msg.get("role") not in ("user", "assistant")
            or not isinstance(msg.get("content"), str)
            or len(msg["content"]) > MAX_MESSAGE_CHARS
        ):
            raise BadRequest("conversationHistory has an invalid message")

    history = conversation_history[-MAX_HISTORY_MESSAGES:]
    while history and history[0]["role"] != "user":
        history = history[1:]

    return message, history


def invoke_gemini(contents):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_ID}:generateContent"
    payload = {
        "contents": contents,
        "generationConfig": {
            "maxOutputTokens": 512,
            "temperature": 0.7,
            "topP": 0.9,
        },
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": get_gemini_api_key(),
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as res:
            return json.loads(res.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        print(f"Gemini HTTP error {e.code}: {error_body}")
        raise Exception(f"Gemini API returned HTTP {e.code}")


def lambda_handler(event, context):
    try:
        message, conversation_history = parse_request(event)

        print("Processing message:", message)
        print("Using model:", MODEL_ID)

        messages = conversation_history.copy()
        messages.append({"role": "user", "content": message})

        # 画面側の role（assistant）を Gemini API の仕様（model）に変換する
        gemini_contents = []
        for msg in messages:
            role = "model" if msg["role"] == "assistant" else "user"
            gemini_contents.append({"role": role, "parts": [{"text": msg["content"]}]})

        response_body = invoke_gemini(gemini_contents)
        print("Gemini response:", json.dumps(response_body, ensure_ascii=False))

        candidates = response_body.get("candidates") or []
        if not candidates or not candidates[0].get("content", {}).get("parts"):
            raise Exception("No response content from Gemini")

        assistant_response = candidates[0]["content"]["parts"][0]["text"]

        messages.append({"role": "assistant", "content": assistant_response})

        return make_response(
            200,
            {
                "success": True,
                "response": assistant_response,
                "conversationHistory": messages,
            },
        )

    except BadRequest as error:
        print("Bad request:", str(error))
        return make_response(400, {"success": False, "error": str(error)})

    except Exception as error:
        print("Error:", str(error))
        return make_response(500, {"success": False, "error": "Internal server error"})