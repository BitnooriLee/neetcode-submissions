class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        #backtracking. i, (j 0...n-1)
        res = []
        path = [["."] * n for _ in range(n)]
        r_s = set()
        c_s = set()
        dig_s = set()
        dig_s2 = set()

        def bt(i):
            if i == n:
                res.append(["".join(row) for row in path])
                return 

            for j in range(n):
                if i not in r_s and j not in c_s and i-j not in dig_s and i+j not in dig_s2:
                    r_s.add(i)
                    c_s.add(j)
                    dig_s.add(i-j)
                    dig_s2.add(i+j)

                    path[i][j] = "Q"
                    bt(i+1)
                    path[i][j] = "."

                    r_s.remove(i)
                    c_s.remove(j)
                    dig_s.remove(i-j)
                    dig_s2.remove(i+j)

        bt(0)

        return res 