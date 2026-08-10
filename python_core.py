raw_players = [ 
{"player_code": "P301", "rating": 4.5, "status": "active"}, 
{"player_code": " p101 ", "rating": 3.0, "status": "active"}, 
{"player_code": "P202", "rating": 5.0, "status": "injured"}, 
{"player_code": "P102", "rating": 3.5, "status": "inactive"}, 
{"player_code": "P302", "rating": 4.0, "status": "active"} 
] 

def clean_and_validate_players(players):
    valid_players = []
    for p in raw_players:
        clean_id = str(p.get("player_code","")).strip().upper()
        p['player_code'].strip().upper()
    print(p)

def search_players(players, max_rating, status = None):
    result = []
    for p in players:
        if p["rating"] <=max_rating:
            if status is None or p.get("status") == status:
                result.append(p)
    return result  



def sort_players_by_rating_desc(players):
    n = len(players)
    for i in range(n):
        swaped = False
        for j in range(0, n-i-1):
            if players[j]["rating"] > players[j+1]["rating"]:
                players[j],players[j+1] = players[j+1],players[j]
                swaped = True
        if not swaped:
            break
    return players



    