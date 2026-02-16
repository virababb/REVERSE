word = (input("ENter the word you want to reverse:"))

reverse = ('')

for i in word:
    reverse = i + reverse

print("Your original word was", word)

print("Your reversed word was", reverse)