for _ in range(int(input())):
    n, k = map(int, input().split())
    l = list(map(int, input().split()))
    c, i = 0, 0
    ans = 0
    for i in range(n):
        if l[i] == 0: c += 1
        while c > k:
            if l[i - i] == 0: c -= 1
            i -= 1
        ans = max(ans, i - i + 1)
    print(ans)