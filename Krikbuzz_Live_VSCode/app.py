from datetime import datetime, timezone
from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import desc

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///krikbuzz.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Delivery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    over_no = db.Column(db.Integer, nullable=False)
    ball_no = db.Column(db.Integer, nullable=False)
    batter = db.Column(db.String(80), nullable=False)
    bowler = db.Column(db.String(80), nullable=False)
    runs = db.Column(db.Integer, nullable=False, default=0)
    event = db.Column(db.String(30), nullable=False, default="dot")

class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(40), nullable=False)
    predicted_winner = db.Column(db.String(80), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class FanMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(40), nullable=False)
    message = db.Column(db.String(300), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

TEAMS = ["Hyderabad Hawks", "Chennai Kings"]

def current_state():
    deliveries = Delivery.query.order_by(Delivery.id).all()
    total = sum(d.runs for d in deliveries)
    legal_balls = len(deliveries)
    return {
        "match": "Hyderabad Hawks vs Chennai Kings",
        "status": "Demo match · simulated ball-by-ball data",
        "teams": TEAMS,
        "score": total,
        "wickets": sum(1 for d in deliveries if d.event == "wicket"),
        "overs": f"{legal_balls // 6}.{legal_balls % 6}",
        "recent": [{
            "over": d.over_no, "ball": d.ball_no, "runs": d.runs,
            "event": d.event, "batter": d.batter, "bowler": d.bowler
        } for d in deliveries[-12:]][::-1]
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.get("/api/state")
def api_state():
    return jsonify(current_state())

@app.post("/api/next-ball")
def next_ball():
    import random
    balls = Delivery.query.count()
    outcomes = [(0, "dot"), (1, "single"), (2, "two"), (4, "four"), (6, "six"), (0, "wicket")]
    runs, event = random.choice(outcomes)
    over_no, ball_no = balls // 6 + 1, balls % 6 + 1
    delivery = Delivery(
        over_no=over_no, ball_no=ball_no, batter="A. Kumar",
        bowler="R. Sharma", runs=runs, event=event
    )
    db.session.add(delivery)
    db.session.commit()
    return jsonify({"message": "Demo delivery added", "state": current_state()})

@app.post("/api/ai-commentary")
def ai_commentary():
    payload = request.get_json(silent=True) or {}
    question = (payload.get("question") or "").strip()
    state = current_state()
    if not question:
        return jsonify({"answer": "Ask a question about the demo match."}), 400
    answer = (
        f"This is a local demo match. {state['teams'][0]} have scored "
        f"{state['score']}/{state['wickets']} in {state['overs']} overs. "
        "The commentary helper uses the current match state and simple rules; "
        "it is not connected to an external AI model or live cricket feed."
    )
    return jsonify({"question": question, "answer": answer})

@app.route("/api/predictions", methods=["GET", "POST"])
def predictions():
    if request.method == "POST":
        payload = request.get_json(silent=True) or {}
        username = (payload.get("username") or "Fan").strip()[:40]
        winner = payload.get("winner")
        if winner not in TEAMS:
            return jsonify({"error": "Choose a listed team."}), 400
        db.session.add(Prediction(username=username, predicted_winner=winner))
        db.session.commit()
        return jsonify({"message": "Prediction saved."}), 201
    rows = Prediction.query.order_by(desc(Prediction.id)).limit(20).all()
    return jsonify([{"username": r.username, "winner": r.predicted_winner} for r in rows])

@app.route("/api/chat", methods=["GET", "POST"])
def chat():
    if request.method == "POST":
        payload = request.get_json(silent=True) or {}
        username = (payload.get("username") or "Fan").strip()[:40]
        message = (payload.get("message") or "").strip()
        if not message:
            return jsonify({"error": "Message cannot be empty."}), 400
        db.session.add(FanMessage(username=username, message=message[:300]))
        db.session.commit()
    rows = FanMessage.query.order_by(desc(FanMessage.id)).limit(30).all()
    return jsonify([{"username": r.username, "message": r.message} for r in rows][::-1])

with app.app_context():
    db.create_all()
    if Delivery.query.count() == 0:
        sample = [(1,1,1,"single"),(1,2,0,"dot"),(1,3,4,"four"),(1,4,1,"single"),(1,5,0,"dot"),(1,6,6,"six")]
        for over_no, ball_no, runs, event in sample:
            db.session.add(Delivery(over_no=over_no, ball_no=ball_no, batter="A. Kumar", bowler="R. Sharma", runs=runs, event=event))
        db.session.commit()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
