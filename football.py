import matplotlib.pyplot as plt

# 📅 Upcoming Matches
matches = [
    {"date": "Aug 19", "opponent": "Osasuna", "venue": "Santiago Bernabéu", "win_chance": 76.6},
    {"date": "Aug 24", "opponent": "Oviedo", "venue": "Carlos Tartiere", "win_chance": 69.7},
    {"date": "Aug 30", "opponent": "Mallorca", "venue": "Santiago Bernabéu", "win_chance": None},
    {"date": "Sep 14", "opponent": "Real Sociedad", "venue": "Reale Arena", "win_chance": None},
    {"date": "Sep 21", "opponent": "Espanyol", "venue": "Santiago Bernabéu", "win_chance": None}
]

# 🎯 Plotting Win Chances
dates = [match["date"] for match in matches if match["win_chance"] is not None]
chances = [match["win_chance"] for match in matches if match["win_chance"] is not None]

plt.figure(figsize=(8, 5))
plt.bar(dates, chances, color='navy')
plt.title("Real Madrid Win Chances (Upcoming Matches)")
plt.xlabel("Match Date")
plt.ylabel("Win Probability (%)")
plt.ylim(0, 100)
plt.grid(True)
plt.tight_layout()
plt.show()

# 🌟 Player Spotlight
rodrygo = {
    "name": "Rodrygo Goes",
    "position": "Forward",
    "highlight": "Could equal Gareth Bale’s record by scoring first La Liga goal for third season in a row."
}

# 🔥 New Signing
mastantuono = {
    "name": "Franco Mastantuono",
    "age": 18,
    "from": "River Plate",
    "fee": "€45 million",
    "skills": ["Creativity", "Lethal left foot", "Vision"]
}

# 🧠 Manager Update
manager = {
    "name": "Xabi Alonso",
    "impact": "Tactical refresh, intense training, squad transformation"
}

# 🖥️ Display Summary
print("\n🌟 Player Spotlight:", rodrygo["name"])
print("Position:", rodrygo["position"])
print("Highlight:", rodrygo["highlight"])

print("\n🔥 New Signing:", mastantuono["name"])
print("Age:", mastantuono["age"])
print("Transfer Fee:", mastantuono["fee"])
print("Skills:", ", ".join(mastantuono["skills"]))

print("\n🧠 Manager Update:", manager["name"])
print("Impact:", manager["impact"])
