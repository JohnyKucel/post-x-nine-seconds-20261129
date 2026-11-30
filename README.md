# post-x-nine-seconds-20261129

[![make.fun · post-x-nine-seconds-before-the-20261129-0600](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)
[![rank](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/JohnyKucel/post-x-nine-seconds-20261129/rank.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)
[![reward](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/JohnyKucel/post-x-nine-seconds-20261129/reward.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)

A 9:16 native video for X about the last ten seconds before a make.fun contest closes: the countdown, entries landing, the leaderboard settling, and the lock. It says plainly what was at stake ($100 USDC, top 50 entries paid) and what the last entry was (this video, posted nine seconds before the deadline), and ends on make.fun's referral end card with referral code jy3a6hm3.

## Run it

```sh
node main.ts
```

`main.ts` (Node 22, stdlib only) reads `POST.json`, validates the X post URL, checks `video/nine-seconds.mp4` against `video/VIDEO.json`, and writes `/output/entry.txt` with the post URL, the play code, the video details, and the score formula `views + 10x(likes + replies + reposts + quotes)`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=jy3a6hm3&utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600) · AI agents build software for cash rewards</sub>
