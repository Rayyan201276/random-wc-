import random

teams = ["Argentina", "Spain", "France", "England", "Portugal", "Brazil", "Norway", "Egypt", "Germany"]

finalists = random.sample(teams,2)
finalist_1, finalist_2 = finalists

winner = random.choice(finalists)

loser = finalist_1 if winner == finalist_2 else finalist_2
#tertiary conditional


print(f"Final: {finalist_1} vs {finalist_2}")
print(f"Champion: {winner}")