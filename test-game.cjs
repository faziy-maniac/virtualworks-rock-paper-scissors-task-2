const test = require("node:test");
const assert = require("node:assert/strict");
const { MOVES, BEATS, normalize, computerMove, decide } = require("./game.js");

test("the rules table has one consistent answer for all nine matchups", () => {
  assert.deepEqual(MOVES, ["rock", "paper", "scissors"]);
  assert.deepEqual(BEATS, { rock: "scissors", paper: "rock", scissors: "paper" });
  for (const player of MOVES) {
    for (const computer of MOVES) {
      const expected = player === computer ? "draw" : BEATS[player] === computer ? "player" : "computer";
      assert.equal(decide(player, computer), expected);
    }
  }
});

test("move shortcuts accept spaces and mixed case", () => {
  assert.equal(normalize(" R "), "rock");
  assert.equal(normalize("PAPER"), "paper");
  assert.equal(normalize("s"), "scissors");
  assert.equal(normalize("sc"), null);
  assert.equal(normalize(""), null);
  assert.equal(normalize(null), null);
});

test("random move selection can return each move", () => {
  assert.equal(computerMove(() => 0), "rock");
  assert.equal(computerMove(() => 0.34), "paper");
  assert.equal(computerMove(() => 0.67), "scissors");
});
