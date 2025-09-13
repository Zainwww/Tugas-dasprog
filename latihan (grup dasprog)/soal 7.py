N = int(input("Berapa? "))
output = ["#","#","*","*"]

for i in range(N):
  i = i%4
  print(output[i], end="")