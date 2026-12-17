
def verify_card_number(card_number):
    card_number = card_number.replace("-", "").replace(" ", "")

    total = 0
    reverse_number = card_number[::-1]

    for i in range(len(reverse_number)):
        digit = int(reverse_number[i])

        if i % 2 == 1:
            digit = digit * 2

            if digit > 9:
                digit = digit - 9

        total += digit

    if total % 10 == 0:
        return "VALID!"
    else:
        return "INVALID!"
