#!/usr/bin/env python3
"""
qr_web_app.py

App Flask migliorata per generare QR code da un URL, con design responsive e moderno.
Requisiti:
    pip install flask segno
Avvio:
    python qr_web_app.py
Poi apri nel browser: http://127.0.0.1:5000
"""

from flask import Flask, render_template_string, request, send_file
import io
import segno
import base64

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Generatore di QR Code</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            margin: 0;
            color: #333;
        }
        .container {
            background: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
            text-align: center;
            width: 90%;
            max-width: 400px;
            box-sizing: border-box;
        }
        h2 {
            margin-bottom: 20px;
            color: #007bff;
        }
        input[type=text] {
            width: 100%;
            padding: 12px;
            border-radius: 8px;
            border: 1px solid #ccc;
            margin-bottom: 15px;
            font-size: 1em;
        }
        button {
            background-color: #007bff;
            color: white;
            padding: 12px 20px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 1em;
            width: 100%;
        }
        button:hover {
            background-color: #0056b3;
        }
        .qr {
            margin-top: 25px;
        }
        img {
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            border: 1px solid #eee;
        }
        .note {
            background: #f0f9ff;
            border: 1px solid #b6e0fe;
            color: #05445e;
            padding: 12px;
            border-radius: 8px;
            margin-top: 25px;
            text-align: left;
            font-size: 0.9em;
        }
        .note ul {
            margin: 0;
            padding-left: 20px;
        }
        @media (max-width: 480px) {
            h2 { font-size: 1.3em; }
            input[type=text] { font-size: 0.9em; }
            button { font-size: 0.9em; }
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>🔗 Generatore di QR Code</h2>
        <form method="POST">
            <input type="text" name="url" placeholder="Inserisci un URL (es. https://example.com)" required>
            <button type="submit">Genera QR</button>
        </form>

        {% if qr_data %}
        <div class="qr">
            <h3>Risultato:</h3>
            <img src="data:image/png;base64,{{ qr_data }}" alt="QR Code">
            <p><a href="/download?url={{ url }}">⬇️ Scarica PNG</a></p>
        </div>
        {% endif %}

        <div class="note">
            <strong>ℹ️ Informazioni utili:</strong>
            <ul>
                <li>I QR code generati sono <strong>gratuiti per sempre</strong>.</li>
                <li>Il QR è <strong>statico</strong>: contiene direttamente l'URL e <strong>non scade mai</strong>.</li>
                <li>Il QR resta valido finché l'indirizzo web di destinazione esiste.</li>
            </ul>
        </div>
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    qr_data = None
    url = None
    if request.method == 'POST':
        url = request.form.get('url')
        if url:
            qr = segno.make(url, error='M')
            buf = io.BytesIO()
            qr.save(buf, kind='png', scale=6)
            buf.seek(0)
            qr_data = base64.b64encode(buf.read()).decode('utf-8')
    return render_template_string(HTML, qr_data=qr_data, url=url)

@app.route('/download')
def download():
    url = request.args.get('url')
    if not url:
        return 'URL mancante', 400
    qr = segno.make(url, error='M')
    buf = io.BytesIO()
    qr.save(buf, kind='png', scale=8)
    buf.seek(0)
    return send_file(buf, mimetype='image/png', as_attachment=True, download_name='qr.png')

if __name__ == '__main__':
    app.run(debug=True)