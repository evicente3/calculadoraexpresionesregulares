#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import cgi
import re
import math

print("Content-type: text/html; charset=utf-8\n")
form = cgi.FieldStorage()
expr = form.getfirst("expr", "")
expr_original = expr
expr = expr.strip()
pattern_validacion = re.compile(r'^[0-9+\-*/().\sraiz]+$')

print("""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Resultado</title>
</head>
<body>
<h1>Resultado de la operacion</h1>
""")

if not expr:
    print("<p>No se ingresó ninguna expresion.</p>")
elif not pattern_validacion.match(expr):
    print(f"<p>Expresion no válida: {expr_original}</p>")
    print("<p>Solo se permiten números, + - * / ( ), espacios y la funcion raiz().</p>")
else:
    try:
        expr_python = expr.replace("raiz(", "math.sqrt(")
        resultado = eval(expr_python, {"__builtins__": None, "math": math}, {})
        resultado_redondeado = round(float(resultado), 2)
        print(f"<p>Expresion ingresada:</p>")
        print(f"<pre>{expr_original}</pre>")
        print(f"<p>Resultado final: <strong>{resultado_redondeado}</strong></p>")
    except Exception as e:
        print(f"<p>Error al evaluar la expresion: {e}</p>")

print("""
<p><a href="/html/index.html">Volver</a></p>
</body>
</html>
""")
