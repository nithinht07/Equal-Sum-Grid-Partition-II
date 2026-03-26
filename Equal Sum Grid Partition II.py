class Solution:
    def canPartitionGrid(self, grid):
        m, n = len(grid), len(grid[0])

        total = sum(sum(row) for row in grid)

        # Count all values
        from collections import Counter
        full_count = Counter()
        for row in grid:
            for val in row:
                full_count[val] += 1

        # ---------- Horizontal Cuts ----------
        top_sum = 0
        top_count = Counter()

        for i in range(m - 1):
            for j in range(n):
                val = grid[i][j]
                top_sum += val
                top_count[val] += 1

            bottom_sum = total - top_sum

            if top_sum == bottom_sum:
                return True

            diff = abs(top_sum - bottom_sum)

            # Identify larger section
            if top_sum > bottom_sum:
                larger_count = top_count
                rows, cols = i + 1, n
            else:
                larger_count = full_count - top_count
                rows, cols = m - (i + 1), n

            if larger_count.get(diff, 0) > 0:
                # Check connectivity condition
                if rows > 1 and cols > 1:
                    return True
                elif rows == 1:
                    # only edge cells allowed
                    # check if diff exists at edges
                    for c in [0, n - 1]:
                        if grid[i][c] == diff or grid[i + 1][c] == diff:
                            return True
                elif cols == 1:
                    for r in [0, rows - 1]:
                        if grid[r][0] == diff:
                            return True

        # ---------- Vertical Cuts ----------
        left_sum = 0
        left_count = Counter()

        for j in range(n - 1):
            for i in range(m):
                val = grid[i][j]
                left_sum += val
                left_count[val] += 1

            right_sum = total - left_sum

            if left_sum == right_sum:
                return True

            diff = abs(left_sum - right_sum)

            if left_sum > right_sum:
                larger_count = left_count
                rows, cols = m, j + 1
            else:
                larger_count = full_count - left_count
                rows, cols = m, n - (j + 1)

            if larger_count.get(diff, 0) > 0:
                if rows > 1 and cols > 1:
                    return True
                elif rows == 1:
                    for c in [0, cols - 1]:
                        if grid[0][c] == diff:
                            return True
                elif cols == 1:
                    for r in [0, m - 1]:
                        if grid[r][j] == diff or grid[r][j + 1] == diff:
                            return True

        return False