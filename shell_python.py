from datetime import date
from core.models import Player, Team

# 1. Lista de seleções para criação
selecoes_lista = [
    {"name": "Brasil", "federation": "CBF", "year_founded": 1914, "is_active": True},
    {"name": "Argentina", "federation": "AFA", "year_founded": 1893, "is_active": True},
    {"name": "França", "federation": "FFF", "year_founded": 1919, "is_active": True},
    {"name": "Alemanha", "federation": "DFB", "year_founded": 1900, "is_active": True},
    {"name": "Itália", "federation": "FIGC", "year_founded": 1898, "is_active": False},
]

# Dicionário dinâmico para mapear o nome da seleção para o objeto criado pelo banco
instancias_times = {}

for dados in selecoes_lista:
    # get_or_create evita erros caso você execute o script mais de uma vez
    time_obj, _ = Team.objects.get_or_create(name=dados["name"], defaults=dados)
    instancias_times[dados["name"]] = time_obj

print(f"Sucesso! {len(instancias_times)} seleções foram mapeadas e garantidas no banco.")

# 2. Dados dos 20 jogadores reais
players_data = [
    {"name": "Vinícius Júnior", "birth_date": date(2000, 7, 12), "height": 1.76, "weight": 73.0, "foot_size": 41.0, "shirt_size": "M", "position": "FW", "number": 7, "foot_preference": "R", "team": "Brasil"},
    {"name": "Rodrygo Goes", "birth_date": date(2001, 1, 9), "height": 1.74, "weight": 64.0, "foot_size": 40.0, "shirt_size": "S", "position": "FW", "number": 10, "foot_preference": "R", "team": "Brasil"},
    {"name": "Marquinhos Aoás", "birth_date": date(1994, 5, 14), "height": 1.83, "weight": 79.0, "foot_size": 42.0, "shirt_size": "L", "position": "DF", "number": 4, "foot_preference": "R", "team": "Brasil"},
    {"name": "Alisson Becker", "birth_date": date(1992, 10, 2), "height": 1.93, "weight": 91.0, "foot_size": 44.0, "shirt_size": "XL", "position": "GK", "number": 1, "foot_preference": "R", "team": "Brasil"},
    {"name": "Lionel Messi", "birth_date": date(1987, 6, 24), "height": 1.70, "weight": 72.0, "foot_size": 40.0, "shirt_size": "S", "position": "FW", "number": 10, "foot_preference": "L", "team": "Argentina"},
    {"name": "Lautaro Martínez", "birth_date": date(1997, 8, 22), "height": 1.74, "weight": 72.0, "foot_size": 41.0, "shirt_size": "M", "position": "FW", "number": 22, "foot_preference": "R", "team": "Argentina"},
    {"name": "Rodrigo De Paul", "birth_date": date(1994, 5, 24), "height": 1.80, "weight": 70.0, "foot_size": 42.0, "shirt_size": "M", "position": "MF", "number": 7, "foot_preference": "R", "team": "Argentina"},
    {"name": "Emiliano Martínez", "birth_date": date(1992, 9, 2), "height": 1.95, "weight": 88.0, "foot_size": 45.0, "shirt_size": "XL", "position": "GK", "number": 23, "foot_preference": "R", "team": "Argentina"},
    {"name": "Kylian Mbappé", "birth_date": date(1998, 12, 20), "height": 1.78, "weight": 75.0, "foot_size": 42.0, "shirt_size": "M", "position": "FW", "number": 10, "foot_preference": "R", "team": "França"},
    {"name": "Antoine Griezmann", "birth_date": date(1991, 3, 21), "height": 1.76, "weight": 73.0, "foot_size": 41.0, "shirt_size": "M", "position": "FW", "number": 7, "foot_preference": "L", "team": "França"},
    {"name": "Aurélien Tchouaméni", "birth_date": date(2000, 1, 27), "height": 1.88, "weight": 81.0, "foot_size": 43.5, "shirt_size": "L", "position": "MF", "number": 8, "foot_preference": "R", "team": "França"},
    {"name": "Theo Hernández", "birth_date": date(1997, 10, 6), "height": 1.84, "weight": 81.0, "foot_size": 43.0, "shirt_size": "L", "position": "DF", "number": 22, "foot_preference": "L", "team": "França"},
    {"name": "Jamal Musiala", "birth_date": date(2003, 2, 26), "height": 1.84, "weight": 72.0, "foot_size": 42.0, "shirt_size": "M", "position": "MF", "number": 10, "foot_preference": "R", "team": "Alemanha"},
    {"name": "Kai Havertz", "birth_date": date(1999, 6, 11), "height": 1.93, "weight": 83.0, "foot_size": 44.0, "shirt_size": "L", "position": "FW", "number": 7, "foot_preference": "L", "team": "Alemanha"},
    {"name": "Joshua Kimmich", "birth_date": date(1995, 2, 8), "height": 1.77, "weight": 75.0, "foot_size": 41.0, "shirt_size": "M", "position": "MF", "number": 6, "foot_preference": "R", "team": "Alemanha"},
    {"name": "Antonio Rüdiger", "birth_date": date(1993, 3, 3), "height": 1.90, "weight": 85.0, "foot_size": 44.0, "shirt_size": "XL", "position": "DF", "number": 2, "foot_preference": "R", "team": "Alemanha"},
    {"name": "Federico Chiesa", "birth_date": date(1997, 10, 25), "height": 1.75, "weight": 70.0, "foot_size": 41.0, "shirt_size": "M", "position": "FW", "number": 14, "foot_preference": "R", "team": "Itália"},
    {"name": "Nicolò Barella", "birth_date": date(1997, 2, 7), "height": 1.72, "weight": 68.0, "foot_size": 40.5, "shirt_size": "S", "position": "MF", "number": 18, "foot_preference": "R", "team": "Itália"},
    {"name": "Alessandro Bastoni", "birth_date": date(1999, 4, 13), "height": 1.90, "weight": 75.0, "foot_size": 44.0, "shirt_size": "L", "position": "DF", "number": 23, "foot_preference": "L", "team": "Itália"},
    {"name": "Gianluigi Donnarumma", "birth_date": date(1999, 2, 25), "height": 1.96, "weight": 90.0, "foot_size": 46.0, "shirt_size": "XL", "position": "GK", "number": 1, "foot_preference": "R", "team": "Itália"}
]

count = 0
for data in players_data:
    # Associa dinamicamente usando a instância recuperada anteriormente da memória
    team_instance = instancias_times.get(data["team"])
    if team_instance:
        Player.objects.create(is_active=True, name=data["name"], birth_date=data["birth_date"], height=data["height"], weight=data["weight"], foot_size=data["foot_size"], shirt_size=data["shirt_size"], position=data["position"], number=data["number"], foot_preference=data["foot_preference"], team=team_instance)
        count += 1
    else:
        print(f"Erro local: A seleção '{data['team']}' não foi mapeada no dicionário temporário.")

print(f"Sucesso! {count} jogadores vinculados e salvos com sucesso.")
