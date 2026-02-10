from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)

# Full English Template to prevent Termux freezing
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>RADAR SMART v5.2</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body { background: #0a0a0a; color: #00ff41; font-family: sans-serif; text-align: center; padding: 20px; }
        .box { border: 2px solid #00ff41; padding: 20px; border-radius: 15px; background: #111; display: inline-block; max-width: 90%; box-shadow: 0 0 20px #00ff41; }
        input { width: 80%; padding: 12px; margin: 10px 0; border-radius: 8px; border: 1px solid #00ff41; background: #000; color: #fff; }
        button { padding: 12px 25px; background: #00ff41; color: #000; border: none; border-radius: 8px; cursor: pointer; font-weight: bold; }
        .alert { margin-top: 20px; padding: 15px; border-radius: 10px; border: 2px solid; font-weight: bold; }
    </style>
</head>
<body>
    <div class="box">
        <h1>🛡️ RADAR SYSTEM v5.2</h1>
        <form method="POST">
            <input type="text" name="url" placeholder="Enter URL here..." required><br>
            <button type="submit">ANALYZE NOW</button>
        </form>
        {% if res %}
        <div class="alert" style="border-color: {{ col }}; color: {{ col }};">
            {{ res }}<br>
            <small style="color: #888;">URL: {{ url }}</small>
        </div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    res, url, col = None, None, "#00ff41"
    if request.method == 'POST':
        url = request.form.get('url').strip()
        try:
            is_secure = url.lower().startswith("https")
            response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=7)
            raw = response.text.lower()
            
            # Logic Counters
            d_count = raw.count('password') + raw.count('login')
            r_count = raw.count('help') + raw.count('relief') + raw.count('humanitarian')

            if r_count > 1: 
                res, col = "SAFE: HUMANITARIAN SITE", "#00ffff"
            elif d_count > 3 and not is_secure:
                res, col = "DANGER: PHISHING RISK", "#ff0000"
            elif d_count > 0:
                res, col = "INFO: SECURE LOGIN DETECTED", "#ffff00"
            else:
                res, col = "SAFE: CLEAN SITE", "#00ff41"
        except:
            res, col = "ERROR: CONNECTION FAILED", "#ff8800"
    return render_template_string(HTML_TEMPLATE, res=res, url=url, col=col)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
