// app.js

App({
  onLaunch: function () {
    console.log('Gomoku game launched');
  },
  globalData: {
    userInfo: null,
    board: [], // Initialize the board
    size: 15, // Size of the Gomoku board
  },
  initializeBoard: function () {
    this.globalData.board = Array(this.globalData.size).fill(null).map(() => Array(this.globalData.size).fill(null));
  },
  // Additional functions can be added here
});
