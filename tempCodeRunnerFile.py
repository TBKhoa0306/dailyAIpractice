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