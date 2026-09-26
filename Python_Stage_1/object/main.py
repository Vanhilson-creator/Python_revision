with open("trades.txt", "r") as file:
    with open("summary.txt", "w") as summary:

        for line in file:
            parts = line.split()

            direction = parts[0]
            entry = parts[1]
            target = parts[2]
            stop = parts[3]

            if direction == "LONG" or direction == "SHORT":
                summary.write(
                    f"Direction: {direction} | Entry: {entry} | "
                    f"Target: {target} | Stop: {stop}\n"
                )