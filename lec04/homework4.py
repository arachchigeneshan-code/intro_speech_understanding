
def next_birthday(date, birthdays):
    birthday = (1, 1)
    list_of_names = []

    for day in birthdays:
        if day > date:
            if birthday == (1, 1) or day < birthday:
                birthday = day
                list_of_names = birthdays[day]

    return birthday, list_of_names


# Example
birthdays = {
    (1, 10): ['John'],
    (12, 07): ['Neshan'],
    (5, 20): ['David'],
    (8, 12): ['Sarah']
}

date = (3, 1)

birthday, list_of_names = next_birthday(date, birthdays)

print("Next birthday:", birthday)
print("Name:", list_of_names)
