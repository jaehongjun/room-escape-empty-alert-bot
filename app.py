from flask import Flask, render_template, jsonify, request
import os
from scheduler_service import scheduler
from constants import BRANCHES, THEMES_BY_BRANCH, THEMES, BRANCH_KO, THEME_KO

app = Flask(__name__, template_folder="templates")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/constants')
def get_constants():
    # Return structured data for the UI to build checkboxes
    return jsonify({
        "branches": BRANCHES,
        "themes_by_branch": THEMES_BY_BRANCH,
        "themes": THEMES,
        "branch_names_ko": BRANCH_KO,
        "theme_names_ko": THEME_KO
    })

@app.route('/api/status')
def get_status():
    return jsonify({
        "is_running": scheduler.is_running,
        "logs": scheduler.get_logs(),
        "targets": scheduler.targets,
        "time_range": scheduler.time_range
    })

@app.route('/api/start', methods=['POST'])
def start_bot():
    scheduler.start()
    return jsonify({"status": "started", "is_running": True})

@app.route('/api/stop', methods=['POST'])
def stop_bot():
    scheduler.stop()
    return jsonify({"status": "stopped", "is_running": False})

@app.route('/api/config', methods=['POST'])
def update_config():
    """
    Expects JSON:
    {
        "targets": [...],
        "time_range": {"start": "09:00", "end": "22:00"}
    }
    """
    data = request.json
    new_targets = data.get('targets', [])
    new_range = data.get('time_range', None)
    scheduler.update_settings(new_targets, new_range)
    return jsonify({"status": "updated", "count": len(new_targets)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
