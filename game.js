(function () {
  "use strict";

  const MOVES = Object.freeze(["rock", "paper", "scissors"]);
  const BEATS = Object.freeze({ rock: "scissors", paper: "rock", scissors: "paper" });

  function normalize(text) {
    if (typeof text !== "string") return null;
    const word = text.trim().toLowerCase();
    const fullMove = { r: "rock", p: "paper", s: "scissors" }[word] || word;
    return MOVES.includes(fullMove) ? fullMove : null;
  }

  function computerMove(random = Math.random) {
    return MOVES[Math.floor(random() * MOVES.length)];
  }

  function decide(player, computer) {
    if (!MOVES.includes(player) || !MOVES.includes(computer)) {
      throw new Error("Both moves must be rock, paper, or scissors.");
    }
    if (player === computer) return "draw";
    return BEATS[player] === computer ? "player" : "computer";
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { MOVES, BEATS, normalize, computerMove, decide };
  }
  if (typeof document === "undefined") return;

  const byId = id => document.getElementById(id);
  const screens = ["welcome", "game", "result"];
  const targetWins = 3;
  let playerWins = 0;
  let computerWins = 0;
  let round = 0;

  function show(screen) {
    for (const id of screens) byId(id).hidden = id !== screen;
  }

  function resetMatch() {
    playerWins = 0;
    computerWins = 0;
    round = 0;
    byId("player-score").textContent = "0";
    byId("computer-score").textContent = "0";
    byId("round-label").textContent = "Round 1";
    byId("round-feedback").textContent = "Choose a move to play round 1.";
    byId("round-feedback").className = "feedback";
    byId("game-title").textContent = "Choose your move.";
    show("game");
  }

  function startMatch() {
    resetMatch();
    byId("game-title").focus();
  }

  function title(move) {
    return move[0].toUpperCase() + move.slice(1);
  }

  function playRound(playerMove) {
    if (!MOVES.includes(playerMove) || playerWins >= targetWins || computerWins >= targetWins) return;
    round++;
    const computer = computerMove();
    const result = decide(playerMove, computer);
    let message;
    if (result === "draw") {
      message = title(playerMove) + " meets " + title(computer) + ". This round is a draw.";
    } else if (result === "player") {
      playerWins++;
      message = title(playerMove) + " beats " + title(computer) + ". You win this round.";
    } else {
      computerWins++;
      message = title(computer) + " beats " + title(playerMove) + ". The computer wins this round.";
    }

    byId("round-label").textContent = "Round " + round;
    byId("player-score").textContent = String(playerWins);
    byId("computer-score").textContent = String(computerWins);
    const feedback = byId("round-feedback");
    feedback.textContent = message;
    feedback.className = "feedback " + (result === "draw" ? "" : result === "player" ? "good" : "bad");

    if (playerWins === targetWins || computerWins === targetWins) finishMatch();
  }

  function finishMatch() {
    const playerWon = playerWins === targetWins;
    byId("result-title").textContent = playerWon ? "You win!" : "The computer wins.";
    byId("result-copy").textContent =
      "The match took " + round + (round === 1 ? " round." : " rounds.") +
      " First to " + targetWins + " round wins.";
    byId("final-player-score").textContent = String(playerWins);
    byId("final-computer-score").textContent = String(computerWins);
    byId("result-dot").style.backgroundColor = playerWon ? "#329879" : "#d65e70";
    show("result");
    byId("result-title").focus();
  }

  byId("start").addEventListener("click", startMatch);
  byId("rematch").addEventListener("click", startMatch);
  for (const button of document.querySelectorAll(".move-button")) {
    button.addEventListener("click", () => playRound(button.dataset.move));
  }
})();
