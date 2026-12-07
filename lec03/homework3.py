def words2characters(words):
    characters = []

    for word in words:
        for character in str(word):
            characters.append(character)
            print(character)

    return characters


words = ['Neshan']
characters = words2characters(words)

print("Characters list:", characters)def words2characters(words):
    characters = []

    for word in words:
        for character in str(word):
            characters.append(character)
            print(character)

    return characters


words = ['Neshan']
characters = words2characters(words)

print("Characters list:", characters)
