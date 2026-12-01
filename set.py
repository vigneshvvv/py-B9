s = {10, 20 ,30,40,50,10}

print(s)

s.add(60)
print(s)

s.update([70,60,80])
print(s)

s.remove(80)
print(s)

s.discard(90)
print(s)

removed = s.pop()
print(s)

a = {10, 20,30,40}
b = {30,40,50,60}

print(a.union(b))
print(a.intersection(b))

print(a.difference(b))

print(a.symmetric_difference(b))