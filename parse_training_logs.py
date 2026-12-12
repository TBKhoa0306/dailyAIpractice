def parse_training_logs(raw_lines: list[str]) -> tuple[list[dict[str, float | int]], int]:
    """Parse the raw logs, skip the error lines and return (valid_logs, error_count)"""
    
    valid_logs : list[dict[str, float | int]] = []
    error_cnt = 0

   
    for line in raw_lines:
        try:
            tmp_dict = {}

            if "=" not in line or "," not in line:
                raise KeyError("The string doesn't contain '=' or ',' ")
                
            parts = [part.strip() for part in line.split(",")]
            for part in parts:
                key, val = part.split("=")
                tmp_dict[key.strip()] = val.strip()
            
            #check
            epoch = int(tmp_dict["epoch"])
            loss = float(tmp_dict["loss"])

            if epoch < 1 or loss < 0:
                raise ValueError("The value of epoch or loss is invalid!")

            valid_logs.append({"epoch": epoch, "loss": loss})
        
        except (ValueError, KeyError):
            error_cnt += 1

    return valid_logs, error_cnt


raw_logs = [
    "epoch=1, loss=0.542",
    "epoch=2, loss=N/A",
    "corrupted_log_line",
    "epoch=3, loss=0.381",
    "epoch=four, loss=0.310",
    "epoch=5, loss=-0.12",
    "epoch=6, loss=0.275",
]

valid, errors = parse_training_logs(raw_logs)
print("Valid logs:", valid)
print("Error count:", errors)

#Output
# Valid logs: [{'epoch': 1, 'loss': 0.542}, {'epoch': 3, 'loss': 0.381}, {'epoch': 6, 'loss': 0.275}]
# Error count: 4