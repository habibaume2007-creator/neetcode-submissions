class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m = len(board)#no of rows 
        n = len(board[0])#no of cols
        w = len(word)#length word
        def backtrack(pos,index):
            i,j = pos
            #base case
            if index == w:
                return True
            if i<0 or i>=m or j<0 or j>=n:
                return False
            if board[i][j] != word[index]:
                return False
            char = board[i][j]
            board[i][j] = "#"
            found = (
                backtrack((i+1,j),index+1) or 
                backtrack((i-1,j),index+1) or
                backtrack((i,j+1),index+1) or
                backtrack((i,j-1),index+1)
            )
            board[i][j] = char
            return found
        for i in range(m):
            for j in range(n):
                if backtrack((i,j),0):
                    return True
        return False






        