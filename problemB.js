// BLOCO 1: Setup do board e estado inicial da tartaruga
let board = [];
for (let i = 0; i < 8; i++) {
    board.push(readline().split(""));
}

let turtle = { row: 7, col: 0, dir: "E" };
let error = false;

// Direcções: [delta_row, delta_col]
const dirs = {
    "N": [-1, 0],
    "S": [1, 0],
    "E": [0, 1],
    "W": [0, -1]
};

// Rotações
const turnRight = { "N": "E", "E": "S", "S": "W", "W": "N" };
const turnLeft  = { "N": "W", "W": "S", "S": "E", "E": "N" };

// BLOCO 2: Funções de movimento
function forward() {
    let [dr, dc] = dirs[turtle.dir];
    let nr = turtle.row + dr;
    let nc = turtle.col + dc;
    if (nr < 0 || nr >= 8 || nc < 0 || nc >= 8) { error = true; return; }
    let cell = board[nr][nc];
    if (cell === "C" || cell === "I") { error = true; return; }
    turtle.row = nr;
    turtle.col = nc;
}
function laser() {
    let [dr, dc] = dirs[turtle.dir];
    let nr = turtle.row + dr;
    let nc = turtle.col + dc;
    if (nr < 0 || nr >= 8 || nc < 0 || nc >= 8) { error = true; return; }
    if (board[nr][nc] === "I") { board[nr][nc] = "."; return; }
    error = true;
}

// BLOCO 3: Loop principal de execução
let program = readline().split("");

for (let i = 0; i < program.length && !error; i++) {
    let instr = program[i];
    if      (instr === "F") forward()
    else if (instr === "R") turtle.dir = turnRight[turtle.dir]
    else if (instr === "L") turtle.dir = turnLeft[turtle.dir]
    else if (instr === "X") laser()
    
}

// BLOCO 4: Output
if (!error && board[turtle.row][turtle.col] === "D") {
    print("Diamond!")
} else {
    print("Bug!")
}