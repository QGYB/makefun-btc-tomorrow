import os

CALL = "Tomorrow BTC squeezes to $50,000 as the Fed's expected 25bp hike lands already priced in and crowded shorts pay for three straight negative funding prints; a daily close below $46,000 kills the call."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(CALL + "\n")
