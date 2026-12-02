from dataclasses import  dataclass
from datetime import datetime
from typing import  List

import  requests
from rich.console import Console
from richer.table import Column, ListTable


OWNER = "2054493"
SESSION = "53616c7465645f5f8b0d23aee092a133ccebbab4c73b5520ad193314f5e3f31f9f7921aef7e3a18fa4f986aad032b85e7ba9ae8266e6d65eceb0c34042ecf2d0"

def fetch_data():
    url = f"https://adventofcode.com/2022/leaderboard/private/view/{OWNER}.json"
    resp = requests.get(url, cookies={"session": SESSION})
    ranking = resp.json()
    return ranking

# @dataclass
# class EarningsDates:
#     one: datetime
#     two: datetime

@dataclass
class StarEarnings:
    number: int
    dates: datetime

@dataclass
class User:
    username: str
    local_score: int
    stars: int
    earnings: List[StarEarnings]

def print_data(data):
    items = []

    for user in data["members"]:
        user_data = data["members"][user]
        username = user_data["name"]
        local_score = user_data["local_score"]
        stars = user_data["stars"]
        earnings = []
        for number in user_data["completion_day_level"]:
            timestamp = user_data["completion_day_level"][number]["1"]["get_star_ts"]
            date = datetime.fromtimestamp(timestamp)
            earnings.append(StarEarnings(int(number), date))

        items.append(User(username, local_score, stars, earnings))

    table = ListTable(
        items,
        columns=[
            Column(name="username"),
            Column(name="local_score", order="desc"),
            Column(name="stars"),
            Column(name="earnings"),
        ]
    )

    console = Console()
    console.print(table)

def main():
    print_data(fetch_data())

if __name__ == "__main__":
    main()
