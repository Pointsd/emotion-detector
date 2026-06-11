"""Emotion detection module.

This module sends text to the Watson NLP EmotionPredict service and
returns a dictionary with the scores for each emotion together with the
dominant emotion.
"""

import json
import requests


def emotion_detector(text_to_analyze):
    """Run emotion detection on the supplied text.

    Args:
        text_to_analyze (str): The statement to be analysed.

    Returns:
        dict: A dictionary with the scores for anger, disgust, fear, joy
        and sadness, plus the dominant emotion. When the Watson service
        returns a 400 (blank/invalid input) every value is ``None``.
    """
    url = ('https://sn-watson-emotion.labs.skills.network/v1/'
           'watson.runtime.nlp.v1/NlpService/EmotionPredict')
    headers = {"grpc-metadata-mm-model-id":
               "emotion_aggregated-workflow_lang_en_stock"}
    myobj = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, json=myobj, headers=headers, timeout=30)

    # Task 7 - error handling: a blank/invalid entry returns status 400.
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    formatted_response = json.loads(response.text)

    emotions = formatted_response['emotionPredictions'][0]['emotion']
    anger = emotions['anger']
    disgust = emotions['disgust']
    fear = emotions['fear']
    joy = emotions['joy']
    sadness = emotions['sadness']

    # The dominant emotion is the one with the highest score.
    dominant_emotion = max(emotions, key=emotions.get)

    return {
        'anger': anger,
        'disgust': disgust,
        'fear': fear,
        'joy': joy,
        'sadness': sadness,
        'dominant_emotion': dominant_emotion
    }
