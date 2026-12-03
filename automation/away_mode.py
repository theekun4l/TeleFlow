import json

def get_away_message():
    with open('data/config.json','r') as f:
        data = json.load(f)

    if data['away_mode']:
        return data['away_message']
    else:
        return None 