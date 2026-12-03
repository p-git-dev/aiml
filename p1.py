board=[' ']*9
win={(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)}

def show():
       print('\n',board[0],board[1],board[2],'\n',board[3],board[4],board[5],'\n',board[6],board[7],board[8])

def winner(p):
        return any(all(board[i]==p for i in w) for w in win)

def dfs(p):
        if winner('X'): return -1
        if winner('O'): return 1
        if ' ' not in board: return 0
        scores=[]
        for i in range(9):
                if board[i]==' ':
                        board[i]=p
                        scores.append(dfs('O' if p=='X' else 'X'))
                        board[i]=' '
        return max(scores) if p=='O' else min(scores)

def computer():
        best,move=-2,None
        for i in range(9):
                if board[i]==' ':
                        board[i]='O'
                        score=dfs('X')
                        board[i]=' '
                        if score>best:
                                best=score
                                move=i
        return move

while(True):
        show()
        pos=int(input("Enter your move [0-8]:"))
        if pos not in range(9) or board[pos] != ' ':
                print("Invalid"); continue
        board[pos]='X'
        if winner('X'):
                show()
                print("Player Wins"); break
        if ' ' not in board:
                show()
                print("Draw"); break
        bot=computer()
        board[bot]='O'
        if winner('O'):
                show()
                print("Bot Wins"); break
        if ' ' not in board:
                show()
                print("Draw"); break
