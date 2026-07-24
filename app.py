import random
from datetime import datetime
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

jokes = [
    "Почему программисты путают Хэллоуин и Рождество? Потому что 31 OCT = 25 DEC.",
    "Какой язык программирования самый пессимистичный? Java — потому что постоянно падает.",
    "Почему Python не умеет играть в покер? Потому что у него всегда открытые карты.",
    "Как фронтендер здоровается с бэкендером? fetch('/api/hello')!",
    "Почему бэкендеры такие спокойные? Потому что все ошибки уходят в логи.",
]

fact_templates = [
    "В этот день все единороги решили взять выходной.",
    "Именно в это время был изобретён самый обычный {day}.",
    "В глобальном масштабе ничего не произошло.",
    "Все коты мира одновременно чихнули, но никто не заметил.",
    "Этот день вошёл в историю как 'День, Когда Все Забыли Запятую'.",
    "В {date} произошло самое обычное ничего.",
]

weekdays = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]


def get_weekday(date_string):
    try:
        date = datetime.strptime(date_string, "%Y-%m-%d")
        return weekdays[date.weekday()]
    except ValueError:
        return "день"


@app.route("/api/hello")
def hello():
    return jsonify({"message": "Привет от Flask!"})


@app.route("/api/joke")
def get_joke():
    return jsonify({"joke": random.choice(jokes)})


@app.route("/api/fact")
def get_fact():
    date = request.args.get("date", "")
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")

    day = get_weekday(date)
    template = random.choice(fact_templates)
    fact = template.format(date=date, day=day)

    return jsonify({"date": date, "fact": fact})


if __name__ == "__main__":
    app.run(debug=True)
