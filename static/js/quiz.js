/**
 * Викторина по роману "Евгений Онегин"
 */

let quizData = null;
let currentQuestion = 0;
let score = 0;
let answered = false;

// Загрузка вопросов
async function loadQuizData() {
    try {
        const response = await fetch('/api/quiz');
        if (!response.ok) throw new Error('Ошибка загрузки');
        quizData = await response.json();
        return true;
    } catch (error) {
        console.error('Ошибка загрузки викторины:', error);
        alert('Не удалось загрузить вопросы. Попробуйте обновить страницу.');
        return false;
    }
}

// Начало викторины
async function startQuiz() {
    if (!quizData) {
        const loaded = await loadQuizData();
        if (!loaded) return;
    }
    
    currentQuestion = 0;
    score = 0;
    answered = false;
    
    document.getElementById('quiz-start').style.display = 'none';
    document.getElementById('quiz-results').style.display = 'none';
    document.getElementById('quiz-question').style.display = 'block';
    
    showQuestion();
}

// Показ вопроса
function showQuestion() {
    const question = quizData.questions[currentQuestion];
    const total = quizData.questions.length;
    
    // Обновление прогресса
    const progress = ((currentQuestion) / total) * 100;
    document.getElementById('progress-fill').style.width = progress + '%';
    document.getElementById('question-counter').textContent = 
        `Вопрос ${currentQuestion + 1} из ${total}`;
    
    // Сложность
    const difficultyMap = {
        'easy': '🟢 Лёгкий',
        'medium': '🟡 Средний',
        'hard': '🔴 Сложный'
    };
    document.getElementById('question-difficulty').textContent = 
        difficultyMap[question.difficulty] || '';
    
    // Вопрос
    document.getElementById('question-text').textContent = question.question;
    
    // Варианты ответов
    const optionsList = document.getElementById('options-list');
    optionsList.innerHTML = '';
    
    question.options.forEach((option, index) => {
        const button = document.createElement('button');
        button.className = 'option-btn';
        button.textContent = option;
        button.onclick = () => selectAnswer(index);
        optionsList.appendChild(button);
    });
    
    // Скрыть обратную связь и кнопку
    document.getElementById('feedback').classList.remove('show', 'correct', 'incorrect');
    document.getElementById('next-btn').style.display = 'none';
    answered = false;
}

// Выбор ответа
function selectAnswer(selectedIndex) {
    if (answered) return;
    answered = true;
    
    const question = quizData.questions[currentQuestion];
    const isCorrect = selectedIndex === question.correct;
    
    if (isCorrect) score++;
    
    // Подсветка ответов
    const buttons = document.querySelectorAll('.option-btn');
    buttons.forEach((btn, index) => {
        btn.disabled = true;
        if (index === question.correct) {
            btn.classList.add('correct');
        } else if (index === selectedIndex && !isCorrect) {
            btn.classList.add('incorrect');
        }
    });
    
    // Показ обратной связи
    const feedback = document.getElementById('feedback');
    feedback.classList.add('show', isCorrect ? 'correct' : 'incorrect');
    
    document.getElementById('feedback-text').textContent = 
        isCorrect ? '✓ Правильно! ' + question.explanation 
                  : '✗ Неправильно. ' + question.explanation;
    document.getElementById('feedback-source').textContent = question.source;
    
    // Показ кнопки "Далее"
    const nextBtn = document.getElementById('next-btn');
    nextBtn.style.display = 'inline-block';
    nextBtn.textContent = currentQuestion < quizData.questions.length - 1 
        ? 'Следующий вопрос' 
        : 'Показать результаты';
}

// Следующий вопрос
function nextQuestion() {
    currentQuestion++;
    
    if (currentQuestion < quizData.questions.length) {
        showQuestion();
    } else {
        showResults();
    }
}

// Показ результатов
function showResults() {
    document.getElementById('quiz-question').style.display = 'none';
    document.getElementById('quiz-results').style.display = 'block';
    
    const total = quizData.questions.length;
    document.getElementById('score-display').textContent = `${score}/${total}`;
    
    // Определение результата
    let result;
    const results = quizData.results;
    
    if (score >= results.excellent.min_score) {
        result = results.excellent;
    } else if (score >= results.good.min_score) {
        result = results.good;
    } else if (score >= results.average.min_score) {
        result = results.average;
    } else {
        result = results.poor;
    }
    
    document.getElementById('score-text').textContent = result.title;
    document.getElementById('result-interpretation').textContent = result.description;
}

// Перезапуск викторины
function restartQuiz() {
    startQuiz();
}

// Предзагрузка данных при загрузке страницы
document.addEventListener('DOMContentLoaded', loadQuizData);
