class Solution(object):
    def countVowelPermutation(self, n):
        MOD = 10**9 + 7
        a = e = i = o = u = 1

        for _ in range(n - 1):
            a, e, i, o, u = (
                (e + i + u) % MOD,   # new a
                (a + i) % MOD,       # new e
                (e + o) % MOD,       # new i
                i % MOD,             # new o
                (i + o) % MOD        # new u
            )

        return (a + e + i + o + u) % MOD
        