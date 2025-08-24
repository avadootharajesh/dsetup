def floodfill(image, sr, sc, color):
    n = len(image)
    m = len(image[0])
    ic = image[sr][sc]
    
    def dfs(i, j):
        if i < 0 or j < 0 or i >= n or j >= m or image[i][j] != ic: return
        image[i][j] = color
        dfs(i + 1, j)
        dfs(i - 1, j)
        dfs(i, j + 1)
        dfs(i, j - 1)

    dfs(sr, sc)
    return image


def test():
    image = [[1,1,1],[1,1,0],[1,0,1]]
    sr = 1
    sc = 1
    color = 2
    for i in floodfill(image, sr, sc, color): print(*i)

test()