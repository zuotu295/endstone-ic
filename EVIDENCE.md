# EndStone · Stable Studionet 61999

[0xD52c1bED494597c9C94FA02F0f6F6DC84Cb30CB3](https://explorer-studio.genlayer.com/address/0xD52c1bED494597c9C94FA02F0f6F6DC84Cb30CB3)

Source SHA-256 `32fc8c5f31de678ab1fd763572e633bd00eece3b30cb88e9b0894fb4a39afaf1`

13 finalized transactions · 10 successful executions · 3 expected errors. All received MAJORITY_AGREE. Each linked transaction includes a distinct hash.

End 1 matched despite reordered language and scored two for red. In end 2, the two distance sets disagreed. Both skips reopened the end after a duplicate reset was rejected. The second attempt agreed on [81] vs [17] and scored one for blue. The final ledger shows RED_WINS, 2–1, red hammer and one archived dispute. A post-match report reverted.

|Action|Signer|Method|Execution|
|---|---|---|---|
|[deploy](https://explorer-studio.genlayer.com/tx/0x5d7da6ea5b9b386d65cf02d282e184edbfb68f0c75cbe389867eabb170693f72)|1|deploy|SUCCESS|
|[start](https://explorer-studio.genlayer.com/tx/0x5ed6d3d785126e75c9ede80b4954716dce1e16efa82f6266376ab0f588c20e5b)|1|start|SUCCESS|
|[first](https://explorer-studio.genlayer.com/tx/0x96a0fd3f9a44a9c230fed4b3032b0092af696bae8133110bd1431efddcd313c3)|1|report|SUCCESS|
|[duplicate](https://explorer-studio.genlayer.com/tx/0x6cb1716be5a9c64b84d6718e87f3a5337fd561de92ed0afe8394719cada01b36)|1|report|Stale or duplicate report|
|[confirm](https://explorer-studio.genlayer.com/tx/0x8a28dddd4bc1f39fffb48f5923e00553df93974b02925fb43bd63d7b083e545b)|2|report|SUCCESS|
|[second](https://explorer-studio.genlayer.com/tx/0x8cb2eb8ab9961b6aeccf9d5bac114752e762450c190902ff5ddaeb1ff006394b)|2|report|SUCCESS|
|[conflict](https://explorer-studio.genlayer.com/tx/0xd67f4659b9ba3d0bd63f182e4795220ead90539386c0e1b58ac50f908cacfb6f)|1|report|SUCCESS|
|[resetBlue](https://explorer-studio.genlayer.com/tx/0xe5ac3b9e4a3f5c613c476de7fc3178f8c2a8b33ebdf576fa8fd5c36fef545eff)|2|reopen|SUCCESS|
|[repeatReset](https://explorer-studio.genlayer.com/tx/0x2d1003b9f3c013334a88be1f08bdac03c2be153754a5a29e6b3f13dcff1d7131)|2|reopen|Stale or duplicate reset|
|[resetRed](https://explorer-studio.genlayer.com/tx/0xbf10a5cd25d3b7f0107e3a907cf10e2ffbf0a651a7b7538a19f7142383ed4997)|1|reopen|SUCCESS|
|[recount](https://explorer-studio.genlayer.com/tx/0x7f8e0334f456cd61d650729338439962c294469c180c1d8aa4563f26dcdc929c)|1|report|SUCCESS|
|[close](https://explorer-studio.genlayer.com/tx/0x37f09a236a4fc0a036be15dfc2b633b8d712bd95af09bfae5cfdc3dedd293c1b)|2|report|SUCCESS|
|[closed](https://explorer-studio.genlayer.com/tx/0x3c7a14763e18f5c3443a4d4fac959db405d3828196ea97b100f62bf2103ca249)|2|report|Active team required|

## Signing addresses

1. `0x09Ef0f719036aFb17fBD2aeD4365b81CD4C379A4`
2. `0x0c6A51bfC80D619edfFEF6d30428019d5D48F7a9`

Full arguments, votes, decoded observations and state reads are in [evidence.json](evidence.json). Run `npm run verify` to query the live network.
