import assert from 'node:assert/strict';
const red = 'Inside the house, red stones are 21 cm and 44 cm from the button. Blue is 86 cm away.';
const repeat = 'Blue has one stone at 86 cm. Red has two, 44 cm and 21 cm. All are in the house.';
const blue =
  'One red stone at 81 cm and one blue stone at 17 cm from the button, both in the house.';
export function scenario(accounts, send, read) {
  send('deploy', 0, 'deploy', []);
  send('start', 0, 'start', [accounts[1], 2]);
  send('first', 0, 'report', [1, 1, 1, red]);
  send('duplicate', 0, 'report', [1, 1, 1, red], 'Stale or duplicate report');
  send('confirm', 1, 'report', [1, 1, 1, repeat]);
  send('second', 1, 'report', [1, 2, 1, blue]);
  send('conflict', 0, 'report', [1, 2, 1, red]);
  send('resetBlue', 1, 'reopen', [1, 2, 1]);
  send('repeatReset', 1, 'reopen', [1, 2, 1], 'Stale or duplicate reset');
  send('resetRed', 0, 'reopen', [1, 2, 1]);
  send('recount', 0, 'report', [1, 2, 2, blue]);
  send('close', 1, 'report', [1, 2, 2, blue]);
  send('closed', 1, 'report', [1, 2, 2, blue], 'Active team required');
  read('game', 1);
}
export function check({ reads, transactions }) {
  const game = reads[0].value;
  assert.equal(game.state, 'RED_WINS');
  assert.equal(game.hammer, 'red');
  assert.deepEqual(game.scores, [2, 1]);
  assert.equal(game.disputes.length, 1);
  for (const [pair, keys] of [
    [game.history[0], ['first', 'confirm']],
    [game.disputes[0], ['conflict', 'second']],
    [game.history[1], ['recount', 'close']],
  ]) {
    keys.forEach((key, i) =>
      assert.deepEqual(JSON.parse(transactions[key].observations[0]), pair.reports[i].stones),
    );
  }
}
