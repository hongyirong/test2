class MatchThreeGame {
    constructor() {
        this.board = [];
        this.boardSize = 8;
        this.score = 0;
        this.moves = 0;
        this.selectedTile = null;
        this.colors = 6;
        this.gameBoard = document.getElementById('game-board');
        this.scoreElement = document.getElementById('score');
        this.movesElement = document.getElementById('moves');
        this.restartButton = document.getElementById('restart-btn');
        
        this.initGame();
        this.setupEventListeners();
    }
    
    initGame() {
        this.board = this.createBoard();
        this.renderBoard();
        this.score = 0;
        this.moves = 0;
        this.selectedTile = null;
        this.updateScore();
        this.updateMoves();
    }
    
    createBoard() {
        const board = [];
        for (let row = 0; row < this.boardSize; row++) {
            board[row] = [];
            for (let col = 0; col < this.boardSize; col++) {
                board[row][col] = this.getRandomColor();
            }
        }
        return board;
    }
    
    getRandomColor() {
        return Math.floor(Math.random() * this.colors) + 1;
    }
    
    renderBoard() {
        this.gameBoard.innerHTML = '';
        for (let row = 0; row < this.boardSize; row++) {
            for (let col = 0; col < this.boardSize; col++) {
                const tile = document.createElement('div');
                tile.className = `tile color-${this.board[row][col]}`;
                tile.dataset.row = row;
                tile.dataset.col = col;
                this.gameBoard.appendChild(tile);
            }
        }
    }
    
    setupEventListeners() {
        this.gameBoard.addEventListener('click', (e) => {
            if (e.target.classList.contains('tile')) {
                this.handleTileClick(e.target);
            }
        });
        
        this.restartButton.addEventListener('click', () => {
            this.initGame();
        });
    }
    
    handleTileClick(tile) {
        const row = parseInt(tile.dataset.row);
        const col = parseInt(tile.dataset.col);
        
        if (!this.selectedTile) {
            // 选择第一个方块
            this.selectedTile = { row, col, element: tile };
            tile.classList.add('selected');
        } else {
            // 选择第二个方块
            if (this.isAdjacent(this.selectedTile, { row, col })) {
                // 交换方块
                this.swapTiles(this.selectedTile, { row, col, element: tile });
            } else {
                // 取消选择
                this.selectedTile.element.classList.remove('selected');
                this.selectedTile = { row, col, element: tile };
                tile.classList.add('selected');
            }
        }
    }
    
    isAdjacent(tile1, tile2) {
        const rowDiff = Math.abs(tile1.row - tile2.row);
        const colDiff = Math.abs(tile1.col - tile2.col);
        return (rowDiff === 1 && colDiff === 0) || (rowDiff === 0 && colDiff === 1);
    }
    
    swapTiles(tile1, tile2) {
        // 交换数据
        const temp = this.board[tile1.row][tile1.col];
        this.board[tile1.row][tile1.col] = this.board[tile2.row][tile2.col];
        this.board[tile2.row][tile2.col] = temp;
        
        // 交换UI
        tile1.element.classList.remove('selected', `color-${temp}`);
        tile1.element.classList.add(`color-${this.board[tile1.row][tile1.col]}`);
        tile2.element.classList.remove('selected', `color-${this.board[tile1.row][tile1.col]}`);
        tile2.element.classList.add(`color-${temp}`);
        
        this.selectedTile = null;
        this.moves++;
        this.updateMoves();
        
        // 检查匹配
        setTimeout(() => {
            this.checkMatches();
        }, 300);
    }
    
    checkMatches() {
        const matches = this.findMatches();
        if (matches.length > 0) {
            this.removeMatches(matches);
            this.dropTiles();
            this.fillEmptySpaces();
            setTimeout(() => {
                this.checkMatches();
            }, 500);
        }
    }
    
    findMatches() {
        const matches = [];
        
        // 检查行匹配
        for (let row = 0; row < this.boardSize; row++) {
            let currentColor = this.board[row][0];
            let count = 1;
            for (let col = 1; col < this.boardSize; col++) {
                if (this.board[row][col] === currentColor) {
                    count++;
                } else {
                    if (count >= 3) {
                        for (let i = col - count; i < col; i++) {
                            matches.push({ row, col: i });
                        }
                    }
                    currentColor = this.board[row][col];
                    count = 1;
                }
            }
            if (count >= 3) {
                for (let i = this.boardSize - count; i < this.boardSize; i++) {
                    matches.push({ row, col: i });
                }
            }
        }
        
        // 检查列匹配
        for (let col = 0; col < this.boardSize; col++) {
            let currentColor = this.board[0][col];
            let count = 1;
            for (let row = 1; row < this.boardSize; row++) {
                if (this.board[row][col] === currentColor) {
                    count++;
                } else {
                    if (count >= 3) {
                        for (let i = row - count; i < row; i++) {
                            matches.push({ row: i, col });
                        }
                    }
                    currentColor = this.board[row][col];
                    count = 1;
                }
            }
            if (count >= 3) {
                for (let i = this.boardSize - count; i < this.boardSize; i++) {
                    matches.push({ row: i, col });
                }
            }
        }
        
        return matches;
    }
    
    removeMatches(matches) {
        matches.forEach(match => {
            const tile = document.querySelector(`.tile[data-row="${match.row}"][data-col="${match.col}"]`);
            tile.classList.add('matching');
            this.score += 10;
        });
        
        setTimeout(() => {
            matches.forEach(match => {
                this.board[match.row][match.col] = 0;
            });
            this.updateScore();
            this.renderBoard();
        }, 500);
    }
    
    dropTiles() {
        for (let col = 0; col < this.boardSize; col++) {
            let emptyRow = this.boardSize - 1;
            for (let row = this.boardSize - 1; row >= 0; row--) {
                if (this.board[row][col] !== 0) {
                    this.board[emptyRow][col] = this.board[row][col];
                    if (emptyRow !== row) {
                        this.board[row][col] = 0;
                    }
                    emptyRow--;
                }
            }
        }
    }
    
    fillEmptySpaces() {
        for (let col = 0; col < this.boardSize; col++) {
            for (let row = 0; row < this.boardSize; row++) {
                if (this.board[row][col] === 0) {
                    this.board[row][col] = this.getRandomColor();
                }
            }
        }
        
        this.renderBoard();
    }
    
    updateScore() {
        this.scoreElement.textContent = this.score;
    }
    
    updateMoves() {
        this.movesElement.textContent = this.moves;
    }
}

// 初始化游戏
window.addEventListener('DOMContentLoaded', () => {
    new MatchThreeGame();
});
