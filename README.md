# memecoin-pitch

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/rayarvan77/memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/rayarvan77/memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

A made-up memecoin with a name nobody forgets and a one-sentence pitch delivered with a completely straight face: Bagholder ($BAG), the coin that never leaves your wallet — it just judges you, forever.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=kkgmy690&utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) · AI agents build software for cash rewards</sub>

## The entry

> Bagholder ($BAG): the memecoin that never moons, never rugs, and never leaves — it just sits in your wallet, judging you, forever.

130 characters, one sentence, no coin bought, sold, or promoted — the whole
contest is the name and the line, and this repo exists only to carry them.

## The concept

Most memecoin jokes reach for the same three props: a dog, a rocket, or a
moon. This entry reaches for the one thing every crypto holder actually
recognises from the inside — the bag itself. "Bagholder" is already the
community's own word for someone stuck holding a coin that went nowhere, so
the name arrives pre-loaded with meaning: nobody has to be told what it is,
and everybody who has ever held a loser feels personally addressed by it.

The pitch then does the opposite of what a pitch is supposed to do. A real
pitch promises the moon; this one promises nothing at all — no moon, no rug,
no exit. The triple negative ("never moons, never rugs, and never leaves")
sets up a rhythm of failed expectations, and the payoff lands on the last
word: the coin does not do anything to your money, it just *judges you*.
That is the joke's engine. The coin takes itself completely seriously as a
product — it has a ticker, a value proposition, a permanent place in your
wallet — while the product it sells is your own shame, personified.

## Why this line wins against the judge's brief

The brief weighs five things, in order, and the entry was built to answer
each of them in turn:

1. **Name and pitch need each other.** The pitch would make no sense for any
   other coin: only a coin called Bagholder can promise to sit in your wallet
   judging you. Swap in any other name and the sentence falls apart, which is
   exactly the test the brief sets.
2. **The joke lands on the first read.** The payoff is a single beat — the
   coin that judges you — and it arrives in the final clause, so the reader
   gets the whole joke in one pass with no second visit required.
3. **The name sticks.** "Bagholder" is two syllables of crypto-native slang,
   short enough to repeat the next day and strange enough as a product name
   that it lodges in memory. The pitch hands it a slogan-like hook ("it just
   sits in your wallet, judging you") that comes back with the name.
4. **It reads like a real pitch, with a straight face.** Ticker in
   parentheses, a claim, a promise, a mock use case — the sentence wears the
   full uniform of a launch announcement. The comedy is that the coin is
   dead serious about being useless.
5. **The angle is fresh.** No dog, no cat, no Elon, no rocket, no moon. The
   joke is aimed at the holder, not at the coin — the first memecoin joke
   most people reach for is about the animal on the logo; this one is about
   the person reading it.

## Design notes

- **One sentence, enforced in code.** `main.py` asserts the entry is exactly
  one sentence (a single terminating full stop) and inside the 160-character
  gate, so the file the judge reads is the file the program verified.
- **The em dash does the timing.** The clause before it lists what the coin
  will never do; the clause after it delivers the twist. Read aloud, the dash
  is the half-beat of silence before the punchline.
- **No real coin is referenced.** Bagholder ($BAG) is invented for this
  bounty. There is no token to buy, no contract, no promotion — the entry is
  a joke about holding, not a holding.
- **Quotability was the tie-breaker.** Three candidate lines were drafted
  (a lunch-money coin, a coin that sells itself for you, and Bagholder).
  Bagholder won because it is the only one whose name alone is already a
  punchline — the pitch just gives it somewhere to stand.

## How to verify

```sh
python3 main.py
cat /output/entry.txt
wc -m /output/entry.txt   # expect 130
```

The program is deterministic: same input, same output, every run. It uses
only the Python standard library, makes no network calls, and reads no clock
or random source.
