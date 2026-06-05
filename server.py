
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
# CORS нужен, чтобы твоя игра могла спокойно общаться с сервером
CORS(app)

# Это наш виртуальный "блокнот" в оперативной памяти, где хранятся игроки
leaderboard = {}

@app.route('/api/score', methods=['POST'])
def save_score():
    data = request.json
    name = data.get('name')
    score = data.get('score')
    
    if name and score is not None:
        # Если игрок уже есть, обновляем рекорд только если новый результат больше
        if name in leaderboard:
            if score > leaderboard[name]:
                leaderboard[name] = score
        else:
            leaderboard[name] = score
        return jsonify({"status": "success"}), 200
    return jsonify({"status": "error", "message": "Invalid data"}), 400

@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    # Сортируем игроков по убыванию очков
    sorted_lb = sorted(leaderboard.items(), key=lambda x: x[1], reverse=True)
    # Берём только ТОП-10
    top_10 = [{"name": name, "score": score} for name, score in sorted_lb[:10]]
    return jsonify(top_10), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
