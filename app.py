from flask import Flask, render_template, request, redirect

app = Flask(__name__)

books = [
    {"id": 1, "title": "Мастер и Маргарита", "author": "Михаил Булгаков"},
    {"id": 2, "title": "Война и мир", "author": "Лев Толстой"},
    {"id": 3, "title": "Идиот", "author": "Федор Достоевский"}
]

next_id = 4


@app.route("/")
def index():
    search = request.args.get("search", "")
    result = []

    for book in books:
        if search.lower() in book["title"].lower():
            result.append(book)

    return render_template("index.html", books=result, search=search)


@app.route("/add", methods=["GET", "POST"])
def add():
    global next_id

    if request.method == "POST":
        books.append({
            "id": next_id,
            "title": request.form["title"],
            "author": request.form["author"]
        })
        next_id += 1
        return redirect("/")

    return render_template("add.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    for book in books:
        if book["id"] == id:
            if request.method == "POST":
                book["title"] = request.form["title"]
                book["author"] = request.form["author"]
                return redirect("/")

            return render_template("edit.html", book=book)

    return "Книга не найдена", 404


@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    for book in books:
        if book["id"] == id:
            books.remove(book)
            break

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, port=5001)