import java.util.Scanner;

public class tictac {

    static char[][] board = {
            {' ', ' ', ' '},
            {' ', ' ', ' '},
            {' ', ' ', ' '}
    };

    static final char HUMAN = 'X';
    static final char AI = 'O';

    
    static void printBoard() {
        System.out.println("\n-------------");
        for (int i = 0; i < 3; i++) {
            System.out.print("| ");
            for (int j = 0; j < 3; j++) {
                System.out.print(board[i][j] + " | ");
            }
            System.out.println("\n-------------");
        }
    }

    
    static boolean isWinner(char p) {
        for (int i = 0; i < 3; i++) {
            if ((board[i][0] == p && board[i][1] == p && board[i][2] == p) ||
                (board[0][i] == p && board[1][i] == p && board[2][i] == p))
                return true;
        }

        return (board[0][0] == p && board[1][1] == p && board[2][2] == p) ||
               (board[0][2] == p && board[1][1] == p && board[2][0] == p);
    }

    
    static boolean isDraw() {
        for (char[] row : board)
            for (char cell : row)
                if (cell == ' ')
                    return false;
        return true;
    }

    
    static int minimax(boolean isMax) {

        if (isWinner(AI)) return 1;
        if (isWinner(HUMAN)) return -1;
        if (isDraw()) return 0;

        int best = isMax ? Integer.MIN_VALUE : Integer.MAX_VALUE;

        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {

                if (board[i][j] == ' ') {
                    board[i][j] = isMax ? AI : HUMAN;

                    int score = minimax(!isMax);

                    board[i][j] = ' ';

                    best = isMax
                            ? Math.max(best, score)
                            : Math.min(best, score);
                }
            }
        }
        return best;
    }

    
    static void aiMove() {
        int bestScore = Integer.MIN_VALUE;
        int row = -1, col = -1;

        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {

                if (board[i][j] == ' ') {
                    board[i][j] = AI;

                    int score = minimax(false);

                    board[i][j] = ' ';

                    if (score > bestScore) {
                        bestScore = score;
                        row = i;
                        col = j;
                    }
                }
            }
        }

        board[row][col] = AI;
        System.out.println("AI placed at position: " + (row + 1) + "," + (col + 1));
    }

    
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        System.out.println("=== Tic Tac Toe: Human (X) vs AI (O) ===");

        while (true) {

            printBoard();

            
            System.out.print("Enter row and column (1-3): ");
            int r = sc.nextInt() - 1;
            int c = sc.nextInt() - 1;

            if (board[r][c] != ' ') {
                System.out.println("Invalid move! Try again.");
                continue;
            }

            board[r][c] = HUMAN;

            if (isWinner(HUMAN)) {
                printBoard();
                System.out.println("🎉 You Win!");
                break;
            }

            if (isDraw()) {
                printBoard();
                System.out.println("It's a Draw!");
                break;
            }

            // AI move
            aiMove();

            if (isWinner(AI)) {
                printBoard();
                System.out.println("🤖 AI Wins! Better luck next time.");
                break;
            }

            if (isDraw()) {
                printBoard();
                System.out.println("It's a Draw!");
                break;
            }
        }

        sc.close();
    }
}
