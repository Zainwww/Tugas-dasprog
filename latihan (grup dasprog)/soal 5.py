#HURUF DIKALI
teks = input().strip().lower()

hasil = 1

for ch in teks:
    if ch == " ":
        continue
    elif ch.isalpha():
        hasil *= ord(ch) - 96
    elif ch.isdigit():
        hasil *= int(ch)


print(hasil)