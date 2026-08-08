import requests


def emotion_detector(text_to_analyse):
    """Detect emotions from text using the Watson NLP service."""
    url = "https://sn-watson-emotion.labs.coursera.org/emotionPredictor"
    payload = {"rawDocument": {"text": text_to_analyse}}

    response = requests.post(url, json=payload)

    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None
        }

    result = response.json()

    emotions = {
        "anger": result["anger"],
        "disgust": result["disgust"],
        "fear": result["fear"],
        "joy": result["joy"],
        "sadness": result["sadness"]
    }

    emotions["dominant_emotion"] = max(emotions, key=emotions.get)
    return emotions
