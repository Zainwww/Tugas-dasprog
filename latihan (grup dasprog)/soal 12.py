#info geser
abjad = "abcdefghijklmnopqrstuvwxyz"

X = input().strip().lower()
Y = input().strip().lower()

if X[0] == " " or Y[-1] == " ":
    print("Mending pulang aja")
    exit()

N = (abjad.index(Y[-1]) - abjad.index(X[0])) % 26

encrypted = ""
for ch in X:
    if ch == " ":
        encrypted += " "
    else:
        pos = abjad.index(ch)
        geser = (pos + N) % 26
        encrypted += abjad[geser]

encrypted = encrypted[::-1]

if encrypted == Y:
    print(f"Silahkan berjalan sejauh {N} Meter")
else:
    print("Mending pulang aja")
