'''

Given 3 points
Check if they are collinear

'''

iscollinear = lambda x1, y1, x2, y2, x3, y3: (y2 - y1) * (x3 - x1) == (y3 - y1) * (x2 - x1)