def change_cords(x1, y1, x2, y2, dict):
    dict["cords"] = [[x1, y1], [x2, y2]]
    dict["width"] = abs(x2 - x1)
    dict["height"] = abs(y1 - y2)
    return dict

rectangle={"wigth": 10, "height": 5, "color": "blue",
           "cords": [[0, 5], [10, 0]]}

change_cords(1,7,4,4, rectangle)
print(rectangle)

