from flask import Flask, request, render_template_string
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Emotion Detection</title>
</head>
<body>
    <h1>Emotion Detection Application</h1>

    <form action="/emotionDetector" method="POST">
        <label>Enter a sentence:</label>
        <input type="text" name="text" placeholder="Enter your text">
        <button type="submit">Analyze</button>
    </form>

    {% if result %}
        <h2>Result</h2>
        <p>{{ result }}</p>
    {% endif %}

    {% if error %}
        <h2>Error</h2>
        <p>{{ error }}</p>
    {% endif %}
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/emotionDetector", methods=["POST"])
def emotion_detector_route():
    text_to_analyse = request.form.get("text", "").strip()

    if not text_to_analyse:
        return render_template_string(
            HTML,
            error="Please enter a valid text."
        ), 400

    result = emotion_detector(text_to_analyse)

    if result["dominant_emotion"] is None:
        return render_template_string(
            HTML,
            error="Invalid text provided."
        ), 400

    result_text = (
        f"For the given statement, the system response is: "
        f"anger: {result['anger']}, "
        f"disgust: {result['disgust']}, "
        f"fear: {result['fear']}, "
        f"joy: {result['joy']} and "
        f"sadness: {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

    return render_template_string(HTML, result=result_text)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
