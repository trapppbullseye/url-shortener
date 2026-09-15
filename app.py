from flask import Flask, jsonify, render_template
app = Flask(__name__)
@app.route('/') def index(): return render_template('index.html', name="url-shortener", desc="Self-hosted URL shortener with analytics")
@app.route('/api/health') def health(): return jsonify({"app":"url-shortener","status":"ok"})
if __name__ == '__main__': app.run(port=5000)
