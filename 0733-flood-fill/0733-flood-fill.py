class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        orig = image[sr][sc]
        if orig == color:
            return image

        def dfs(r: int, c: int) -> None:
            if 0 <= r < len(image) and 0 <= c < len(image[0]) and image[r][c] == orig:
                image[r][c] = color
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    dfs(r + dr, c + dc)

        dfs(sr, sc)
        return image