from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulação de um banco de dados (RDBMS)
tasks = [
    {"id": 1, "title": "Configurar Servidor AWS", "done": False},
    {"id": 2, "title": "Revisar Arquitetura MSA", "done": False}
]

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def add_task():
    new_task = request.json
    tasks.append(new_task)
    return jsonify(new_task), 201

if __name__ == '__main__':
    app.run(debug=True)
