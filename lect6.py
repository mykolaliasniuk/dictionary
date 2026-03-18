rectengle={"wigth": 7, "height": 6,
           "color": "blue", "cords": [[0, 6],[7, 0]]}
print(rectengle["height"])
print(rectengle["cords"][1])
print(rectengle.get("wigth"))
if rectengle.get("area")==None:
    rectengle["area"]=rectengle["wigth"]*rectengle["height"]
print(rectengle["area"])
print(rectengle)