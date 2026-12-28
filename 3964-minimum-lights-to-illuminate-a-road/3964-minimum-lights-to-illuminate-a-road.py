class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * n

        # Mark the coverage of existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                if r + 1 < n:
                    diff[r + 1] -= 1

        ans = 0
        coverage = 0
        count = 0

        # Find consecutive positions not illuminated
        for x in diff:
            coverage += x

            if coverage == 0:
                count += 1
            else:
                ans += (count + 2) // 3
                count = 0

        ans += (count + 2) // 3

        return ans