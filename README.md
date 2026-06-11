# Emotion Detector — AI-Based Web Application

A web application that detects the emotions expressed in a piece of text.
It is built with **Python**, the **Watson NLP EmotionPredict** library and
**Flask**, and is the final project of the IBM *Developing AI Applications
with Python and Flask* course.

## Features

- Detects five emotions: **anger, disgust, fear, joy, sadness**
- Returns the **dominant emotion** for the supplied statement
- Web interface served with **Flask**
- Error handling for blank / invalid input (HTTP 400)
- Unit-tested package and a perfect (10/10) **pylint** static-analysis score

## Project structure

```
emotion-detector/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── static/
│   └── mywebscript.js
├── templates/
│   └── index.html
├── server.py
├── test_emotion_detection.py
└── README.md
```

## Usage

```bash
python3 server.py
```

Then open `http://localhost:5000` in your browser, type a statement and
click **Run Sentiment Analysis**.

## Author

Delaver ([@Pointsd](https://github.com/Pointsd))
