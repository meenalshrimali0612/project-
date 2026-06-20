from helper import substitution_encrypt

def caesar_encrypt(text, key):

    result = ""

    for ch in text:

        if ch.isalpha():

            if ch.isupper():

                result += chr((ord(ch)-65+key)%26+65)

            else:

                result += chr((ord(ch)-97+key)%26+97)

        elif ch.isdigit():

            result += str((int(ch)+key)%10)

        else:

            result += ch

    return result


def substitute(text):

    encrypted = ""

    for ch in text:

        encrypted += substitution_encrypt.get(ch, ch)

    return encrypted


def encrypt(text, key):

    step1 = caesar_encrypt(text, key)

    step2 = step1[::-1]

    step3 = substitute(step2)

    return step3