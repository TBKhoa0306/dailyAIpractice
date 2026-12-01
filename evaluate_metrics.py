from typing import List

def evaluate_metrics (y_true : List[int], y_pred : List[int]) -> dict[str , float]:
    """This function is create in order to calculate Accuracy, Precision, Recall and F1-score for Binary Classification"""
    
    if len(y_true) != len(y_pred) or len(y_true) == 0:
        raise ValueError ("y_true and y_pred must be the same length and not empty.")
    
    tp = sum(1 for t , p in zip(y_true, y_pred) if t == 1 and p == 1) #zip() means collect ele inside two lists
    tn = sum(1 for t , p in zip (y_true, y_pred) if t == 0 and p == 0)
    fp = sum(1 for t , p in zip (y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t , p in zip (y_true, y_pred) if t == 1 and p == 0)

    # Calculate the indicators
    accuracy = (tp + tn) / (tp +tn + fp + fn) # (tp +tn + fp + fn) = len(y_true)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0 # if to avoid "mau so " = 0 then return 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (2*precision*recall) / (precision + recall) if (precision + recall) > 0 else 0.0
    
    # Return a dict
    return {
        "accuracy" : round(accuracy , 4),
        "precision" : round(precision , 4),
        "recall" : round(recall , 4),
        "f1_score" : round(f1 , 4)
    }
print("Normal:", evaluate_metrics([1, 0, 1, 1, 0, 1, 0, 0, 1, 0], [1, 0, 1, 0, 0, 1, 1, 0, 0, 0]))
print("All-zero pred:", evaluate_metrics([1, 0, 1, 0], [0, 0, 0, 0]))
    






