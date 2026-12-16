even = 0
odd = 0
soldiers = int(input())
weapons = list(map(int, input().split()))
for weapon in weapons:
    if weapon % 2 == 0:
        even += 1
    else:
        odd += 1
if even > odd:
    print("READY FOR BATTLE")
else:
    print("NOT READY")