// Rule tests for js/logic.js. Run: node --test tests/
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');
const L = require('../js/logic.js');
const bank = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'bank', 'question_bank.json'), 'utf8'));
const game = (o = {}) => L.newGame(bank, Object.assign({ mode: 'teams', names: ['Blue', 'Orange'], board: 1, bonus: true, penalty: true, seed: 7 }, o));
const firstId = (s, cat, v) => s.board.cells[cat][v];
const plainId = s => L.boardIds(s.board).find(id => id !== s.board.bonusId);

test('js/bank.js is in step with the bank', () => {
  const js = fs.readFileSync(path.join(__dirname, '..', 'js', 'bank.js'), 'utf8');
  const built = JSON.parse(js.slice(js.indexOf('window.BANK=') + 12, js.lastIndexOf(';')).replace(/<\\\//g, '</'));
  assert.deepStrictEqual(built.items, bank.items);
  assert.deepStrictEqual(built.categories, bank.categories);
});
const CELLS = bank.categories.length * bank.values.length;   // 35
test('fixed boards 1 to 4 fill every cell and share no clues', () => {
  const seen = new Set();
  for (const b of [1, 2, 3, 4]) {
    const ids = L.boardIds(game({ board: b }).board);
    assert.strictEqual(ids.length, CELLS);
    for (const id of ids) { assert.strictEqual(L.boardOf(L.itemOf(bank, id)), b); assert.ok(!seen.has(id)); seen.add(id); }
  }
  assert.strictEqual(seen.size, 4 * CELLS);
  assert.deepStrictEqual([1, 2, 3, 4].map(b => game({ board: b }).board.finalId), ['FIN-1', 'FIN-2', 'FIN-3', 'FIN-4']);
});
test('the IDs column: a fixed board draws from its own IDs, other columns stay fixed, and replays reach every term', () => {
  const idsOn = (b, v) => bank.items.filter(i => i.cat === 'IDS' && i.value === v && L.boardOf(i) === b).map(i => i.id).sort();
  for (const b of [1, 2, 3, 4]) {
    const fixed = JSON.stringify(Object.fromEntries(Object.entries(game({ board: b, seed: 1 }).board.cells).filter(([k]) => k !== 'IDS')));
    const drawn = {};
    for (let seed = 1; seed <= 80; seed++) {
      const s = game({ board: b, seed });
      assert.strictEqual(JSON.stringify(Object.fromEntries(Object.entries(s.board.cells).filter(([k]) => k !== 'IDS'))), fixed);
      for (const v of bank.values) {
        const id = s.board.cells.IDS[v];
        assert.ok(idsOn(b, v).includes(id), `${id} is not on board ${b} at ${v}`);
        (drawn[v] = drawn[v] || new Set()).add(id);
      }
    }
    for (const v of bank.values) assert.deepStrictEqual([...drawn[v]].sort(), idsOn(b, v), `board ${b} ${v}: every term comes up`);
  }
});
test('random board: one clue per cell with the right category and value, mixed across boards', () => {
  let mixed = false;
  for (let seed = 1; seed <= 25; seed++) {
    const s = game({ board: 'random', seed });
    for (const c of bank.categories) for (const v of bank.values) {
      const it = L.itemOf(bank, s.board.cells[c.key][v]);
      assert.strictEqual(it.cat, c.key); assert.strictEqual(it.value, v);
    }
    assert.strictEqual(new Set(L.boardIds(s.board)).size, CELLS);
    assert.strictEqual(L.itemOf(bank, s.board.finalId).cat, 'FINAL');
    if (new Set(L.boardIds(s.board).map(id => L.boardOf(L.itemOf(bank, id)))).size > 1) mixed = true;
  }
  assert.ok(mixed);
});
test('bonus clue: one per board, never in the 100 or 200 row, absent when switched off', () => {
  for (let seed = 1; seed <= 40; seed++) {
    const s = game({ board: 'random', seed });
    assert.ok(L.boardIds(s.board).includes(s.board.bonusId));
    assert.ok(L.itemOf(bank, s.board.bonusId).value >= 300);
  }
  assert.strictEqual(game({ bonus: false }).board.bonusId, null);
});
test('same seed gives the same game; choice order is stable, complete, and has one correct choice', () => {
  assert.deepStrictEqual(game({ board: 'random', seed: 99 }).board, game({ board: 'random', seed: 99 }).board);
  const s = game(); const positions = new Set();
  for (const it of bank.items) {
    const o = L.choiceOrder(s, it);
    assert.deepStrictEqual(o, L.choiceOrder(s, it));
    assert.strictEqual(o.filter(c => c.correct).length, 1);
    assert.strictEqual(o.find(c => c.correct).text, it.choices[0]);
    assert.deepStrictEqual(o.map(c => c.text).sort(), it.choices.slice().sort());
    positions.add(o.findIndex(c => c.correct));
  }
  assert.strictEqual(positions.size, 4, 'the correct choice should land in every position somewhere in the bank');
});
test('team scoring: right adds, wrong subtracts when the penalty is on, and the right team picks next', () => {
  const s = game(); const id = plainId(s); const v = L.itemOf(bank, id).value;
  assert.strictEqual(L.markAttempt(s, bank, id, 0, false), -v);
  assert.strictEqual(L.markAttempt(s, bank, id, 0, true), 0, 'a team cannot answer the same clue twice');
  assert.strictEqual(L.markAttempt(s, bank, id, 1, true), v);
  assert.deepStrictEqual(s.players.map(p => p.score), [-v, v]);
  assert.strictEqual(s.turn, 1);
  L.closeClue(s, id);
  assert.ok(L.isPlayed(s, id));
  assert.strictEqual(L.markAttempt(s, bank, id, 0, true), 0, 'a closed clue cannot be scored again');
  assert.strictEqual(L.remaining(s), CELLS - 1);
});
test('three and four teams: names, defaults, limits, and turn order', () => {
  const four = game({ teams: 4, names: ['Realists', 'Liberals', '', 'Constructivists'] });
  assert.deepStrictEqual(four.players.map(p => p.name), ['Realists', 'Liberals', 'Team C', 'Constructivists']);
  assert.deepStrictEqual(game({ teams: 3, names: [] }).players.map(p => p.name), ['Team A', 'Team B', 'Team C']);
  assert.strictEqual(game({ teams: 9 }).players.length, 4, 'never more than four teams');
  assert.strictEqual(game({ teams: 1 }).players.length, 2, 'never fewer than two teams');
  assert.strictEqual(game({ teams: undefined, names: ['A', 'B', 'C'] }).players.length, 3, 'without a count, the names decide');
  assert.strictEqual(game({ mode: 'solo', teams: 4 }).players.length, 1, 'solo ignores the team count');
  const id = plainId(four), v = L.itemOf(bank, id).value;
  [0, 1, 2].forEach(p => assert.strictEqual(L.markAttempt(four, bank, id, p, false), -v));
  assert.strictEqual(L.markAttempt(four, bank, id, 3, true), v);
  assert.strictEqual(four.turn, 3, 'the fourth team was right, so it picks next');
  assert.deepStrictEqual(four.players.map(p => p.score), [-v, -v, -v, v]);
});
test('leaders with more than two teams: one winner, a tie for first, or everyone tied', () => {
  const s = game({ teams: 4 });
  [500, 900, 300, 900].forEach((x, i) => L.setScore(s, i, x));
  assert.deepStrictEqual(L.leaders(s), [1, 3]);
  L.setScore(s, 3, 800); assert.deepStrictEqual(L.leaders(s), [1]);
  assert.deepStrictEqual(L.leaders(game({ teams: 3 })), [0, 1, 2]);
});
test('saved games with three or four teams restore; impossible team counts do not', () => {
  for (const n of [2, 3, 4]) { const s = game({ teams: n }); assert.deepStrictEqual(L.restore(JSON.stringify(s), bank), s); }
  const five = game({ teams: 4 }); five.players.push({ name: 'E', score: 0, right: 0, wrong: 0 });
  assert.strictEqual(L.restore(five, bank), null);
  const lone = game(); lone.players.pop();
  assert.strictEqual(L.restore(lone, bank), null);
  const soloTwo = game({ mode: 'solo' }); soloTwo.players.push({ name: 'X', score: 0, right: 0, wrong: 0 });
  assert.strictEqual(L.restore(soloTwo, bank), null);
});
test('no penalty: wrong answers cost nothing for teams when switched off, and never in solo play', () => {
  const t = game({ penalty: false }); const id = plainId(t);
  assert.strictEqual(L.markAttempt(t, bank, id, 0, false), 0);
  assert.strictEqual(t.players[0].wrong, 1);
  const s = game({ mode: 'solo', penalty: true });
  assert.strictEqual(s.players.length, 1); assert.strictEqual(s.settings.penalty, false);
  assert.strictEqual(L.markAttempt(s, bank, plainId(s), 0, false), 0);
  assert.strictEqual(s.players[0].score, 0);
});
test('wagers: limits, clamping, and a wager is always at risk', () => {
  assert.deepStrictEqual(L.wagerLimits(0, 'bonus'), { min: 100, max: 500 });
  assert.deepStrictEqual(L.wagerLimits(-300, 'bonus'), { min: 100, max: 500 });
  assert.deepStrictEqual(L.wagerLimits(1800, 'bonus'), { min: 100, max: 1800 });
  assert.deepStrictEqual(L.wagerLimits(1800, 'final'), { min: 0, max: 1800 });
  assert.strictEqual(L.clampWager('99999', L.wagerLimits(1200, 'bonus')), 1200);
  assert.strictEqual(L.clampWager('-5', L.wagerLimits(1200, 'bonus')), 100);
  assert.strictEqual(L.clampWager('abc', L.wagerLimits(1200, 'final')), 0);
  const s = game({ mode: 'solo' }); s.players[0].score = 900;
  assert.strictEqual(L.markAttempt(s, bank, s.board.bonusId, 0, false, 5000), -900, 'solo still loses a wager, capped at the score');
  const t = game({ penalty: false }); t.players[1].score = 200;
  assert.strictEqual(L.markAttempt(t, bank, t.board.bonusId, 1, true, 400), 400);
  assert.strictEqual(t.players[1].score, 600);
});
test('a full game: board, final round, winner, and the missed list', () => {
  const s = game({ bonus: false }); const ids = L.boardIds(s.board);
  ids.forEach((id, n) => { if (n % 3 === 0) L.markAttempt(s, bank, id, n % 2, true); else if (n % 3 === 1) L.markAttempt(s, bank, id, 0, false); L.closeClue(s, id); });
  assert.ok(L.isBoardDone(s));
  assert.strictEqual(L.missed(s, bank).length, CELLS - Math.ceil(CELLS / 3));
  assert.strictEqual(L.markFinal(s, 0, 100, true), 0, 'no final scoring before the final round starts');
  L.startFinal(s);
  const before = s.players.map(p => p.score);
  assert.strictEqual(L.markFinal(s, 0, 99999, false), -Math.max(before[0], 500));
  assert.strictEqual(L.markFinal(s, 0, 100, true), 0, 'one final answer per team');
  assert.strictEqual(L.markFinal(s, 1, 300, true), 300);
  L.finish(s);
  assert.strictEqual(s.phase, 'done');
  assert.deepStrictEqual(L.leaders(s), [1]);
  assert.strictEqual(L.missed(s, bank).length, CELLS - Math.ceil(CELLS / 3), 'the final was answered correctly by one team');
  const tie = game(); assert.deepStrictEqual(L.leaders(tie), [0, 1]);
});
test('edit scores and restore a saved game; reject damaged or stale saves', () => {
  const s = game(); L.setScore(s, 0, '750'); L.setScore(s, 1, 'x');
  assert.deepStrictEqual(s.players.map(p => p.score), [750, 0]);
  const back = L.restore(JSON.stringify(s), bank);
  assert.deepStrictEqual(back, s);
  assert.strictEqual(L.restore('not json', bank), null);
  assert.strictEqual(L.restore(null, bank), null);
  assert.strictEqual(L.restore(JSON.stringify(Object.assign({}, s, { v: 0 })), bank), null);
  const stale = JSON.parse(JSON.stringify(s)); stale.board.cells.PAR[100] = 'PAR-100-9';
  assert.strictEqual(L.restore(stale, bank), null);
});
