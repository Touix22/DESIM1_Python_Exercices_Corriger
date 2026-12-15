import sys


scores = [120, 450, 300, 450, 90]

if len(sys.argv) > 1:
    scores = [int(score) for score in sys.argv[1:]]

print(f"Dernier: {scores[-1]}")
print(f"Meilleur: {max(scores)}")
print(f"Top: {sorted(scores, reverse=True)[:3]}")

nouveau_score = int(input())

scores.append(nouveau_score)
print(f"Scores: {scores}")
