"""
Unit тесты для Flask приложения "Евгений Онегин"
"""

import pytest
import json
import os
import sys

# Добавляем корневую директорию в путь
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app, load_json


@pytest.fixture
def client():
    """Создание тестового клиента Flask"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestRoutes:
    """Тесты маршрутов Flask"""
    
    def test_index_page(self, client):
        """Тест главной страницы"""
        response = client.get('/')
        assert response.status_code == 200
        assert 'Евгений Онегин'.encode('utf-8') in response.data
    
    def test_profile_page(self, client):
        """Тест страницы профиля"""
        response = client.get('/profile')
        assert response.status_code == 200
        assert 'Образ'.encode('utf-8') in response.data
    
    def test_relations_page(self, client):
        """Тест страницы взаимоотношений"""
        response = client.get('/relations')
        assert response.status_code == 200
        assert 'Взаимоотношения'.encode('utf-8') in response.data
    
    def test_plot_page(self, client):
        """Тест страницы сюжета"""
        response = client.get('/plot')
        assert response.status_code == 200
        assert 'Сюжет'.encode('utf-8') in response.data
    
    def test_game_page(self, client):
        """Тест страницы викторины"""
        response = client.get('/game')
        assert response.status_code == 200
        assert 'Викторина'.encode('utf-8') in response.data
    
    def test_404_page(self, client):
        """Тест страницы 404"""
        response = client.get('/nonexistent-page')
        assert response.status_code == 404
        assert '404'.encode('utf-8') in response.data


class TestAPI:
    """Тесты API endpoints"""
    
    def test_quiz_api(self, client):
        """Тест API викторины"""
        response = client.get('/api/quiz')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert 'questions' in data
        assert len(data['questions']) >= 10
    
    def test_quiz_question_structure(self, client):
        """Тест структуры вопросов викторины"""
        response = client.get('/api/quiz')
        data = json.loads(response.data)
        
        question = data['questions'][0]
        assert 'id' in question
        assert 'question' in question
        assert 'options' in question
        assert 'correct' in question
        assert 'explanation' in question
        assert len(question['options']) == 4


class TestDataLoading:
    """Тесты загрузки JSON данных"""
    
    def test_load_profile_json(self):
        """Тест загрузки profile.json"""
        data = load_json('profile.json')
        assert 'appearance' in data
        assert 'psychology' in data
        assert 'evolution' in data
    
    def test_load_relations_json(self):
        """Тест загрузки relations.json"""
        data = load_json('relations.json')
        assert 'tatiana' in data
        assert 'lensky' in data
        assert 'olga' in data
    
    def test_load_plot_json(self):
        """Тест загрузки plot.json"""
        data = load_json('plot.json')
        assert 'events' in data
        assert len(data['events']) > 0
    
    def test_load_quiz_json(self):
        """Тест загрузки quiz.json"""
        data = load_json('quiz.json')
        assert 'questions' in data
        assert 'results' in data
    
    def test_load_nonexistent_json(self):
        """Тест загрузки несуществующего файла"""
        data = load_json('nonexistent.json')
        assert data == {}


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
