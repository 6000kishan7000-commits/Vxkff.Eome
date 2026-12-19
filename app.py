app = Flask(app.py)

@app.route('/trigger', methods=['POST'])def trigger_emote():
    data = request.get_json()
    uid = data.get('uid')
    team_code = data.get('team_code')
    emote_id = data.get('emote_id')

    # यहाँ गेम सर्वर API को जोड़ने का लॉजिक आएगा
    print(f"Triggering {emote_id} for UID: {uid}")
    return jsonify({"status": "success", "message": f"Emote triggered in game"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
  
