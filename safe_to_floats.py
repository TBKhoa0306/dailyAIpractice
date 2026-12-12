from typing import Any

def safe_to_floats(raw_items: list[Any]) -> tuple[list[float], int]:
    """Convert valid elements to floats and count element errors"""
    
    valid_floats: list[float] = []
    error_cnt = 0

    for item in raw_items:
        try: 
            valid_floats.append(float(item))
        except (ValueError, TypeError):
            error_cnt += 1
    
    return valid_floats, error_cnt

items = ["3.5", "abc", None, "10", "-2.5", "N/A"]
nums, errs = safe_to_floats(items)
print("Valid:", nums)
print("Errors:", errs)
