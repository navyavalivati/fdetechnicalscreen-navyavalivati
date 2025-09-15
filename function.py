def sort(width, height, length, mass):
   
    volume = width * height * length

    bulky = False
    if volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150:
        bulky = True

    heavy = False
    if mass >= 20:
        heavy = True

    if bulky and heavy:
        return "REJECTED"
    elif bulky or heavy:
        return "SPECIAL"
    else:
        return "STANDARD"

