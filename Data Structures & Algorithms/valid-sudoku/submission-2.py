class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        n = len(board)
        a = []

        for i in board:
            print(i)


        for k in range(3):
            for i in range(n+1):
                print('i',i)
                if i % 3 == 0 and i!=0:
                    print(a)
                    b = set(a)
                    if len(a)!=len(b):
                        return False
                    a = []
                if i != 9:
            
                    for j in range(3*k, (3*k)+3):
                        print('j',j)
                        print(board[i][j])
                        if board[i][j] != '.':
                            a.append(board[i][j])
                    # print(board[i][j])
                # print(a)
        
        
        
        
        r = []
        for i in range(n):
            r = []
            for j in range(9):
                if board[i][j] !='.':
                    r.append(board[i][j])
            print('r',r)
            x = set(r)
            if len(x) != len(r):
                return False

        c = []
        for i in range(9):
            c = []
            for j in range(9):
                if board[j][i] != '.':
                    c.append(board[j][i])
            print('c', c)
            b = set(c)
            if len(b) != len(c):
                return False




        return True
        