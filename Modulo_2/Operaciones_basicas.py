from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
     return """<a href="/s">SUMA</A>
     <br>
               <a href="/r">RESTA</A>
     <br>
               <a href="/m">MULTIPLICACION</A>
     <br>
               <a href="/d">DIVISION</A>"""
@app.route("/s")
def s():
     n1 = 5
     n2 = 3
     r = n1 + n2
     return f"""<h1>Suma de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} + {n2} = {r}</h1>
    """
@app.route("/r")
def r():
     n1= 10
     n2 = 3
     r= n1 - n2
     return f"""<h1>Resta de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} - {n2} = {r}</h1>
    """
@app.route("/m")
def m():
     n1= 5
     n2 = 3
     r= n1 * n2
     return f"""<h1>Multiplicacion de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} x {n2} = {r}</h1>
    """
@app.route("/d")
def d():
     n1= 5
     n2 = 3
     r= n1 / n2
     return f"""<h1>Divicion de dos numeros con flask y jinja</h1>
    <br>
    <h1>{n1} / {n2} = {r}</h1>
    """
