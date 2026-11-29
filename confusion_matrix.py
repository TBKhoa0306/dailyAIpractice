from pprint import pprint
y_true = ["cat", "dog", "cat", "bird", "dog", "cat", "bird", "dog"]
y_pred = ["cat", "cat", "cat", "bird", "dog", "dog", "cat", "dog"]

# Classify tow original lists: ['bird', 'cat', 'dog']
classes = list(sorted(set(y_true) | set(y_pred)))

# Create a dicts on dict
'''
WAY 1: using for loop only
matrix = {}
for actual in classes:
    inner_dict = {}
    for pred in classes:
        inner_dict[pred] = 0
    matrix[actual] = inner_dict
'''
# WAY 2: using for comprehension
matrix = {actual: {pred: 0 for pred in classes} for actual in classes}

# Counting from two original lists
for i in range(len(y_true)):
    true = y_true[i]
    pred = y_pred[i]
    matrix[true][pred] += 1

# Calculate recall class 
recall_class = {
   c : round(matrix[c][c] / sum(matrix[c].values()) , 2 )
   for c in matrix
}

print("Confusion matrix:")
pprint(matrix)
print("Per-class Recall: ", recall_class)