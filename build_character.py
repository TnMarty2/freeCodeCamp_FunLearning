full_dot = '●'
empty_dot = '○'

# def create_character(name, strength, intelligence, charisma):
#     if not isinstance(name, str):
#         return ('The character name should be a string')

#     if len(name) > 10:
#         return ('The character name is too long')
    
#     if " " in name:
#         return ('The character name should not contain spaces')

#     if not all(isinstance(stat, int) for stat in [strength, intelligence, charisma]):
#         return "All stats should be integers."

#     if all(isinstance(stat < 1, int) for stat in [strength, intelligence, charisma]):
#         return "All stats should be no less than 1"
    
#     if strength > 4 or intelligence > 4 or charisma > 4:
#         return "All stats should be no more than 4."

#     if strength + intelligence + charisma != 7:
#         return "The character should start with 7 points."

#     str_line = "STR " + full * strength + empty * (10 - strength)
#     int_line = "INT " + full * intelligence + empty * (10 - intelligence)
#     cha_line = "CHA " + full * charisma + empty * (10 - charisma)

#     return f"{name}\n{str_line}\n{int_line}\n{cha_line}"

# print(create_character("ren", 4, 2, 1))

# full_dot = '●'
# empty_dot = '○'

def create_character(name, strength, intelligence, charisma):
    # Rule 2: name must be a string
    if not isinstance(name, str):
        return "The character name should be a string"

    # Rule 3: name max length 10
    if len(name) > 10:
        return "The character name is too long"

    # Rule 4: name must not contain spaces
    if " " in name:
        return "The character name should not contain spaces"

    # Rule 5: all stats must be integers
    for s in (strength, intelligence, charisma):
        if not isinstance(s, int):
            return "All stats should be integers"

    # Rule 6: stats must be >= 1
    for s in (strength, intelligence, charisma):
        if s < 1:
            return "All stats should be no less than 1"

    # Rule 7: stats must be <= 4
    for s in (strength, intelligence, charisma):
        if s > 4:
            return "All stats should be no more than 4"

    # Rule 8: stats must sum to 7
    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"

    # Rule 9 & 10: correct output format
    def make_bar(value):
        return full_dot * value + empty_dot * (10 - value)

    return (
        f"{name}\n"
        f"STR {make_bar(strength)}\n"
        f"INT {make_bar(intelligence)}\n"
        f"CHA {make_bar(charisma)}"
    )
