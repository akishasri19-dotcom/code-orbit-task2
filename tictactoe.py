"""Tic-Tac-Toe: you are X, the computer is O and uses the Minimax algorithm."""

WINS = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def show(b):
    # Empty squares show their number so you know what to type
    c = [v if v != " " else str(i + 1) for i, v in enumerate(b)]
    print(f"\n {c[0]} | {c[1]} | {c[2]}\n---+---+---\n {c[3]} | {c[4]} | {c[5]}"
          f"\n---+---+---\n {c[6]} | {c[7]} | {c[8]}\n")

def winner(b):
    for x, y, z in WINS:
        if b[x] != " " and b[x] == b[y] == b[z]:
            return b[x]
    return "Draw" if " " not in b else None

def minimax(b, computer_turn):
    """Try every possible future game. O wants a high score, X a low one."""
    result = winner(b)
    if result:
        return {"O": 1, "X": -1, "Draw": 0}[result]
    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if computer_turn else "X"
            scores.append(minimax(b, not computer_turn))
            b[i] = " "  # undo the trial move
    return max(scores) if computer_turn else min(scores)

def best_move(b):
    def score(i):
        b[i] = "O"
        s = minimax(b, False)
        b[i] = " "
        return s
    return max((i for i in range(9) if b[i] == " "), key=score)

def main():
    board = [" "] * 9
    show(board)
    while True:
        move = input("Your move (1-9): ").strip()
        if move not in [str(n) for n in range(1, 10)] or board[int(move) - 1] != " ":
            print("Invalid move, try again.")
            continue
        board[int(move) - 1] = "X"
        show(board)
        if not winner(board):
            print("Computer's move:")
            board[best_move(board)] = "O"
            show(board)
        result = winner(board)
        if result:
            print({"X": "You win!", "O": "Computer wins!", "Draw": "It's a draw!"}[result])
            break

if __name__ == "__main__":
    main()
