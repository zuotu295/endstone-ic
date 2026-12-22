# EndStone

[Contract](https://explorer-studio.genlayer.com/address/0xD52c1bED494597c9C94FA02F0f6F6DC84Cb30CB3) · [Receipts](EVIDENCE.md) · [Source](contracts/main.py)

A two-skip curling match protocol for clubs without a shared scorekeeper. Teams can submit differently worded end reports. Neither skip can post points directly, silently overwrite a report or force a disputed end to count.

## Record a match

1. Red calls `start(blueAddress, 2)`. Choose one to eight ends. Blue starts with the hammer (last stone).
2. Each skip calls `report(1, 1, 1, note)` with game, end, attempt and a public measurement report. Example: “Inside the house, red stones are 21 cm and 44 cm from the button. Blue is 86 cm away.”
3. Validators independently extract the two sorted distance lists from each note. Strict equivalence compares the normalized lists for that report. Measurements must be whole centimetres in [0,183], with up to eight per side. The two teams must also agree on every distance. Equal scores derived from different lists are insufficient.
4. Agreement adds one point for each stone strictly closer than the nearest opposing stone. A blank keeps the hammer. Otherwise the other side gets it. A mismatch enters `DISPUTED` with scores frozen. Both skips must `reopen(1, 2, 1)` to archive a disputed second end and start attempt 2. The eighth jointly reopened dispute voids the game.
5. Read `game(1)` for JSON containing the active attempt, reports, disputes, scoring history and winner. Fixed-length matches may end in a draw.

This is a club convention with a simplified house boundary and no extra ends. The model can misread a report. Both teams can collude, the second can copy the first, and either can stall. The protocol reconciles signed accounts of measurements. It has no independent sensor or physical umpire.

## Studionet example

End 1 matched despite reordered language and scored two for red. In end 2, the two distance sets disagreed. Both skips reopened the end after a duplicate reset was rejected. The second attempt agreed on [81] vs [17] and scored one for blue. The final ledger shows RED_WINS, 2–1, red hammer and one archived dispute. A post-match report reverted.

Stable Studionet · chain 61999 · `https://studio.genlayer.com/api`
Contract `0xD52c1bED494597c9C94FA02F0f6F6DC84Cb30CB3`

From the repository root with Node 24 and Python 3.12, run the offline rules and read the deployed state.

```sh
npm ci
npm test
node --input-type=module <<'JS'
import { read } from './scripts/studionet.mjs';
console.log(await read('0xD52c1bED494597c9C94FA02F0f6F6DC84Cb30CB3', 'game', [1]));
JS
npm run verify
```

## Reproducibility

The [scenario](scripts/scenario.mjs) contains the ordered calls, signers and business assertions. Local unit tests stub the GenVM boundary to isolate rules. The read-only verifier checks the actual network, source bytes, sender, target, decoded arguments, final status, execution result, expected errors, majority decision, votes, equivalence outputs and finalized state against [the recorded evidence](evidence.json). A missing deployment or lost history after a network reset will fail verification.

Reproduce [GenVM lint](LINT.json) using the SDK dependency pinned on the first line of the contract.

```sh
python -m pip install genvm-linter==0.11.0
GENVM_VERSION=v0.2.16 genvm-lint check contracts/main.py --json
sha256sum contracts/main.py
```

For a separate deployment only, work in a disposable checkout and move `evidence.json` aside first. Run `RUN_FILE=/tmp/EndStone-fresh.keys STUDIONET_FAUCET=1 npm run accept` with a fresh private checkpoint path. This creates test accounts, requests test units and submits the scenario. Protect the checkpoint outside Git. Reuse it to resume an interrupted run, then securely remove it. The verifier requires no keys.
