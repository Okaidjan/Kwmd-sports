from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KWMD Sports</title>
<style>
body{font-family:Arial;background:#0f172a;color:white;text-align:center;padding:20px}
h1{color:#facc15;font-size:32px}
.card{background:#1e293b;padding:20px;border-radius:15px;margin:15px 0;text-align:left}
a{color:#38bdf8;text-decoration:none}
.btn{background:#facc15;color:black;padding:12px 20px;border-radius:10px;display:inline-block;font-weight:bold;margin-top:10px}
</style>
</head>
<body>
<h1>⚽ KWMD SPORTS</h1>
<p>All Sports. One App. - By Stephen Okai</p>
<a class="btn" href="/">Home</a> <a class="btn" href="/fifa">FIFA Rules</a>

<div class="card">
<h2>🏆 Today's Matches</h2>
<p>⚽ Arsenal vs Chelsea - 7:00 PM</p>
<p>⚽ Real Madrid vs Barcelona - 8:30 PM</p>
<p>🏀 Lakers vs Celtics - 11:00 PM</p>
<p>🎾 Alcaraz vs Sinner - 4:00 PM</p>
</div>

<div class="card">
<h2>🔥 Live Scores</h2>
<p>Arsenal 2 - 1 Chelsea (67')</p>
<p>Man City 1 - 0 Liverpool (45')</p>
<p>Hearts of Oak 1 - 1 Kotoko (FT)</p>
</div>

<div class="card">
<h2>📰 Latest News</h2>
<p>• Ghana Black Stars qualify for AFCON</p>
<p>• Mbappe scores hat-trick for Real Madrid</p>
<p>• Kudus Mohammed wins Player of the Month</p>
</div>

<p>Made in Ghana 🇬🇭 | KWMD Sports</p>
</body>
</html>
"""

FIFA = """
<!DOCTYPE html>
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>FIFA Rules - KWMD</title>
<style>body{font-family:Arial;background:#0f172a;color:white;padding:20px}h1{color:#facc15}.card{background:#1e293b;padding:15px;border-radius:12px;margin:12px 0}a{color:#38bdf8}</style></head>
<body><a href="/">← Back to Home</a>
<h1>📖 FIFA Rules</h1>
<div class="card"><h3>1. Match Duration</h3><p>90 minutes - 2 halves of 45 mins + extra time.</p></div>
<div class="card"><h3>2. Players</h3><p>11 players per team. Minimum 7 to start.</p></div>
<div class="card"><h3>3. Offside</h3><p>Player is offside if nearer to opponent goal than ball and second-last opponent when ball is played.</p></div>
<div class="card"><h3>4. Fouls & Cards</h3><p>Yellow = Warning. 2 Yellows = Red. Red = Sent off.</p></div>
<div class="card"><h3>5. Penalty</h3><p>Foul inside box = Penalty kick from 11 metres.</p></div>
<div class="card"><h3>6. VAR</h3><p>Video Assistant Referee checks goals, penalties, red cards.</p></div>
</body></html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/fifa")
def fifa():
    return render_template_string(FIFA)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
