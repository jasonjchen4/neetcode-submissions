class Solution:
    def checkrow(self, row: int, board: List[List[str]]) -> bool:
        array = board[row]
        myset = set()
        for s in array:
            if s in myset and s != ".":
                return False
            myset.add(s)
        return True 
    def checkcol(self, col: int, board: List[List[str]]) -> bool:
        array = []
        for i in range(len(board[0])):
            array.append(board[i][col])
        myset = set()
        for s in array:
            if s in myset and s != ".":
                return False
            myset.add(s)
        return True      
    def checkbox(self, x: int, y:int, board: List[List[str]]) -> bool:
        array = []
        for i in range(x,x+3,1):
            for z in range(y,y+3,1):
                array.append(board[i][z])
        myset= set()
        for s in array:
            if s in myset and s != ".":
                return False
            myset.add(s)
        return True 
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(len(board)):
            if not self.checkrow(row, board):
                return False
        for col in range(len(board)):
            if not self.checkcol(col, board):
                return False 
        for col in range(0,len(board), 3):
            for row in range(0, len(board),3):
                if not self.checkbox(row, col, board):
                    return False
        return True
