#IF ELIF ELSE
S1, S2, S3 =list(map(str,input().split()))
panjang_S1 = len(S1)
panjang_S2 = len(S2)
panjang_S3 = len(S3)
if panjang_S2> panjang_S1:
  if panjang_S2>panjang_S3:
    print("yeehaaw")
  elif panjang_S2<panjang_S3:
    print("Woohoohoo")
elif panjang_S2<panjang_S1:
  if panjang_S2<panjang_S3:
    print("yeehaaw")
  elif panjang_S2>panjang_S3:
    print("Woohoohoo")
else:
  print("Hebwueh")