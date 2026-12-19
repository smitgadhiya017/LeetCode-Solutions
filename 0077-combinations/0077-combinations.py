class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        r = []
        arr = []

        def generator(i):
            if len(arr) == k:
                r.append(arr.copy())
                return

            for j in range(i, n + 1):
                arr.append(j)
                generator(j + 1)
                arr.pop()

        generator(1)
        return r