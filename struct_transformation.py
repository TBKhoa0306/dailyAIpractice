raw_records = [
    {"name": "An", "age": 20, "score": 70},
    {"name": "Bình", "score": 85},
    {"name": "Chi", "age": 22, "score": -10},
    {"name": "Dũng", "age": 21, "score": 90},
    {"name": "Em", "age": 23, "score": 100}
]

# Check valid items
valid_fields = []
for field in raw_records:
    if "age" in field and field.get("score" , -1) >= 0:
        valid_fields.append(field["name"])

valid_ages = []
valid_scores = []

# Take ages and scores base on valid name
for name in raw_records:
    for i in range(len(valid_fields)):
        if name["name"] == valid_fields[i]:
            valid_ages.append(name["age"])
            valid_scores.append(name["score"])

columnar_data = {
    "name" : valid_fields,
    "ages" : valid_ages,
    "scores" : valid_scores
}

# Scaling score row
scores = columnar_data["scores"]
min_s, max_s = min(scores), max(scores)
scaled_scores = [round((s - min_s) / (max_s - min_s), 2) for s in scores]

print("Columnar data: ",columnar_data)
print("Scaled scores: ", scaled_scores)
