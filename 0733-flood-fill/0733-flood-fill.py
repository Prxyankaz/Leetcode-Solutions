class Solution(object):
    def floodFill(self, image, sr, sc, color):
        """
        :type image: List[List[int]]
        :type sr: int
        :type sc: int
        :type color: int
        :rtype: List[List[int]]
        """
        from collections import deque



        initial_color=image[sr][sc]
        
        if initial_color == color:
            return image
        q=deque([(sr,sc)])

        directions=[(-1,0),(1,0),(0,-1),(0,1)]
        while q:
            sr1,sc1=q.popleft()
            image[sr1][sc1]=color
            for dx,dy in directions:
                x1=sr1+dx
                y1=sc1+dy

                if 0<=x1<len(image) and 0<=y1<len(image[0]) and image[x1][y1]==initial_color:
                    q.append((x1,y1))
        return image
            