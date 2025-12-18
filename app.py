from flask import Flask
from controllers.user_controller import user_bp
from controllers.story_controller import story_bp
from controllers.comment_controller import comment_bp
from controllers.tag_controller import tag_bp
from controllers.procedure_controller import procedure_bp

app = Flask(__name__)

app.register_blueprint(user_bp)
app.register_blueprint(story_bp)
app.register_blueprint(comment_bp)
app.register_blueprint(tag_bp)
app.register_blueprint(procedure_bp)

@app.route('/')
def index():
    return '''
    <h1>Instagram Stories API</h1>
    <p>База даних створена успішно!</p>
    <h3>Основні ендпоінти:</h3>
    <ul>
        <li><a href="/users">GET /users</a> - Користувачі</li>
        <li><a href="/stories">GET /stories</a> - Історії</li>
        <li><a href="/procedures/story-stats">GET /procedures/story-stats</a> - Статистика</li>
        <li><a href="/procedures/test-triggers">GET /procedures/test-triggers</a> - Тест тригерів</li>
    </ul>
    '''

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)