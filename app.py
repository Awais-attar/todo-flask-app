from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

tasks = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_tasks")
def get_tasks():
    return jsonify(tasks)

@app.route("/add_task", methods=["POST"])
def add_task():
    data = request.json
    task = data.get("task")

    if task:
        tasks.append(task)

    return jsonify({"message": "Task added"})

@app.route("/delete_task/<int:index>", methods=["DELETE"])
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

    return jsonify({"message": "Task deleted"})

if __name__ == "__main__":
    app.run(debug=True)