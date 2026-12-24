# 집합

## add x
## remove x
## check x
## toggle x
## all
## empty

import sys
input = sys.stdin.readline

m = int(input())
s = [0] * 21  # 1~20까지

for _ in range(m):
    cmd = input().split()
    if cmd[0] == 'add':
        s[int(cmd[1])] = 1
    elif cmd[0] == 'remove':
        s[int(cmd[1])] = 0
    elif cmd[0] == 'check':
        print(s[int(cmd[1])])
    elif cmd[0] == 'toggle':
        x = int(cmd[1])
        s[x] = 1 - s[x]
    elif cmd[0] == 'all':
        s = [1] * 21
    elif cmd[0] == 'empty':
        s = [0] * 21


