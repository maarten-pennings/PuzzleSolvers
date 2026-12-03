# Frog swap
# Maarten Pennings
# 2026 December 3

order = 2
board = [ ">" for i in range(order) ] + ["_"] + [ "<" for i in range(order) ]
winboard = [ "<" for i in range(order) ] + ["_"] + [ ">" for i in range(order) ]

def moves(board,n):
  if board == winboard: return 1,0
  gapix = board.index("_")
  n=n+1
  ll=w0=l0=w1=l1=w2=l2=w3=l3=0
  if gapix>1 and board[gapix-2] == ">":
    board[gapix], board[gapix-2] = board[gapix-2], board[gapix]
    w0,l0=moves(board,n)
    print( f"{"|    "*n}>> : {"".join(board)} : {w0}/{l0} : {n}" )
    board[gapix], board[gapix-2] = board[gapix-2], board[gapix]
  if gapix<len(board)-2 and board[gapix+2] == "<":
    board[gapix], board[gapix+2] = board[gapix+2], board[gapix]
    w1,l1=moves(board,n)
    print( f"{"|    "*n}<< : {"".join(board)} : {w1}/{l1} : {n}" )
    board[gapix], board[gapix+2] = board[gapix+2], board[gapix]
  if gapix>0 and board[gapix-1] == ">":
    board[gapix], board[gapix-1] = board[gapix-1], board[gapix]
    w2,l2=moves(board,n)
    print( f"{"|    "*n}>_ : {"".join(board)} : {w2}/{l2} : {n}" )
    board[gapix], board[gapix-1] = board[gapix-1], board[gapix]
  if gapix<len(board)-1 and board[gapix+1] == "<":
    board[gapix], board[gapix+1] = board[gapix+1], board[gapix]
    w3,l3=moves(board,n)
    print( f"{"|    "*n}_< : {"".join(board)} : {w3}/{l3} : {n}" )
    board[gapix], board[gapix+1] = board[gapix+1], board[gapix]
  if w0+w1+w2+w3+l0+l1+l2+l3==0 : ll=1 # no further moves possible, count as loss
  return w0+w1+w2+w3, ll+l0+l1+l2+l3

print( "output format:")
print( " move : state : wins/losses : depth")
print()
print("move:")
print( " >>   jump by a left2right-frog")
print( " >_   shift by a left2right-frog")
print( " <<   jump by a right2left-frog")
print( " _<   shift by a right2left-frog")
print()
print("state:")
print( " >    a left2right-frog")
print( " <    a right2left-frog")
print( " _    the empty space")
print()


w,l= moves(board,0)
print( f"{''.join(board)} : {w}/{l} : 0" )
