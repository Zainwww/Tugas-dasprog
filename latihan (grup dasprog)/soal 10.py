N = int(input("Berapa? "))
M = int(input("Berapa? "))
output2 = ["#","*"]
output1 = ["*","#"]

for i in range(N):
  for j in range(M):
    if i == 0:
      print(output1[j%2], end="")
    elif i%2 == 0:
      print(output1[j%2], end="")
    else:
      print(output2[j%2], end="")
  print("")