"""
Веб-сайт о Евгении Онегине
Flask приложение для изучения образа главного героя романа А.С. Пушкина
"""

from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

def load_json(filename):
    """Загрузка данных из JSON файла"""
    filepath = os.path.join('data', filename)
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}

@app.route('/')
def index():
    """Главная страница"""
    return render_template('index.html')

@app.route('/profile')
def profile():
    """Страница профиля персонажа"""
    data = load_json('profile.json')
    return render_template('profile.html', profile=data)

@app.route('/relations')
def relations():
    """Страница взаимоотношений"""
    data = load_json('relations.json')
    return render_template('relations.html', relations=data, character=None)

@app.route('/relations/<character>')
def relations_detail(character):
    """Детальная страница отношений с конкретным персонажем"""
    data = load_json('relations.json')
    char_data = data.get(character, {})
    return render_template('relations.html', relations=data, character=character, char_data=char_data)

@app.route('/plot')
def plot():
    """Страница сюжетных линий"""
    data = load_json('plot.json')
    return render_template('plot.html', plot=data)

@app.route('/game')
def game():
    """Страница мини-игры"""
    return render_template('game.html')

@app.route('/api/quiz')
def api_quiz():
    """API endpoint для получения вопросов викторины"""
    data = load_json('quiz.json')
    return jsonify(data)

@app.errorhandler(404)
def page_not_found(e):
    """Обработчик ошибки 404"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Обработчик ошибки 500"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True)
