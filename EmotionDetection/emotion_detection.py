"""Emotion detection using the Watson NLP EmotionPredict service."""
import json
import requests


def emotion_detector(text_to_analyse):
    """Return emotion scores and the dominant emotion for the given text."""
    url = ("https://sn-watson-emotion.labs.skills.network/v1/"
           "watson.runtime.nlp.v1/NlpService/EmotionPredict")
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    payload = {"raw_document": {"text": text_to_analyse}}
    response = requests.post(url, json=payload, headers=headers, timeout=10)

    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    scores = json.loads(response.text)["emotionPredictions"][0]["emotion"]
    result = {
        "anger": scores["anger"],
        "disgust": scores["disgust"],
        "fear": scores["fear"],
        "joy": scores["joy"],
        "sadness": scores["sadness"],
    }
    result["dominant_emotion"] = max(result, key=result.get)
    return result
