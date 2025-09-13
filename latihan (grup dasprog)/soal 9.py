N = int(input("Berapa? "))
output1 = ["#","*"]
output2 = ["*","#"]

for i in range(N):
  if N%2 == 1:
    print(output1[i%2],end="")
  else:
    print(output2[i%2],end="")
