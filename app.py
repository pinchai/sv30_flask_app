from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.get("/add-product")
def home():
    return render_template("add.html")


@app.get("/")
@app.get("/product-list")
def productList():
    connection = sqlite3.connect("app.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM product")
    rows = cursor.fetchall()
    connection.close()
    pro_list = []
    for item in rows:
        pro_list.append(
            {
                "id": item[0],
                "name": item[1],
                "cost": item[2],
                "price": item[3],
                "image_url": item[4],
            }
        )
    return render_template("list.html", products=pro_list)


@app.post("/add-product")
def addProduct():
    form = request.form
    # assert False, form["name"]
    connection = sqlite3.connect("app.db")
    cursor = connection.cursor()
    cursor.execute(f"""
                   INSERT INTO product(id, name, cost, price, image_url)
                   VALUES (null, ?, ?, ?, ?)
                   """, [
        form["name"],
        form["cost"],
        form["price"],
        form["img_url"]
    ]
                   )
    connection.commit()
    return redirect('/')


@app.post("/delete-product")
def deleteProduct():
    form = request.form
    pro_id = form["id"]
    # assert False, form["name"]
    connection = sqlite3.connect("app.db")
    cursor = connection.cursor()
    cursor.execute("DELETE FROM product WHERE id = ?", [pro_id,])
    connection.commit()
    return redirect('/')
