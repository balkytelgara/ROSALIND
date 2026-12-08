s = input().split()
d = {}

for i in s:
  d[i] = d.get(i, 0) + 1

for i in d.keys():
  print(i, d[i])