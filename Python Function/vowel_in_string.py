check = input("Enter a word : ")
count = 0

for ch in check:
    if ch in "aeiouAEIOU":
       count += 1

print("Total Vowels = ",count)

