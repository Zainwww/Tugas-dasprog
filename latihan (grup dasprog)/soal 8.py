N = int(input("Berapa? "))
M = int(input("Berapa? "))
output1 = ["*","*","#","#"]
output2 = ["#","#","*","*"]

for i in range(N):
  for j in range(M):
    if i == 0:
      print(output1[j%4], end="")
    elif i%2 == 0:
      print(output1[j%4], end="")
    else:
      print(output2[j%4], end="")
  print("")