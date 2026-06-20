from helper import substitution_decrypt

def reverse_substitution(text):

    decrypted = ""

    for ch in text:

        decrypted += substitution_decrypt.get(ch, ch)

    return decrypted


def caesar_decrypt(text, key):

    result = ""

    for ch in text:

        if ch.isalpha():

            if ch.isupper():

                result += chr((ord(ch)-65-key)%26+65)

            else:

                result += chr((ord(ch)-97-key)%26+97)

        elif ch.isdigit():

            result += str((int(ch)-key)%10)

        else:

            result += ch

    return result


def decrypt(text, key):

    step1 = reverse_substitution(text)

    step2 = step1[::-1]

    step3 = caesar_decrypt(step2, key)

    return step3