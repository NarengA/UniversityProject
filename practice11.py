with open("output.txt", "w", encoding="utf-8") as f:
    print("سلام دنیا!", file=f)

with open("output.txt", "w", encoding="utf-8") as f:
    f.write("سلام دنیا!\n")
f.close()