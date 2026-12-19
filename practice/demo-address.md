# Demo · One address, one building card

Korea keeps a public record of its buildings: what they are for, how big they are, and when they opened. It is called 건축물대장, the building register. We give Claude one address, and it puts the record on one page.

Our address is the building we are sitting in: **강원특별자치도 동해시 천곡동 361-1 (덕골길 25), Donghae Youth Center**.

Korean version: [demo-address.ko.md](demo-address.ko.md)

## Get ready

The tool is [archhub-mcp](https://github.com/chrisryugj/archhub-mcp) by chrisryugj. It reads open data from the Ministry of Land, Infrastructure and Transport. You don't need a key.

Make an empty folder, open a terminal there, and connect the tool.

```
claude mcp add --transport http archhub https://mcp.gomdori.app/archhub
```

```
claude
```

## 1 · Ask with one address

```
Use archhub. The address is 강원특별자치도 동해시 천곡동 361-1. Find the building register and the history of this land. Make building-card.html, one page in simple English with the Korean words next to it: name, use, structure, floors, height, floor area, dates, earthquake design, zoning, and a short timeline. Write the source and today's date at the bottom. If something is missing, write "not in the record". Don't guess.
```

```
Open building-card.html for me.
```

This is our first card, from December 19, 2026, **before the check**: [demo-building-card.html](demo-building-card.html). Yours may look different.

The tool needs the lot number address (동 + number). If you only have a street address, look it up at [juso.go.kr](https://www.juso.go.kr).

## 2 · Let another one check

```
Use a new subagent as a checker. It asks archhub again and compares every number in building-card.html. Don't fix anything. Tell us what doesn't match, and where two records disagree.
```

In our test the checker took about two minutes. It found permits missing from the first card, and places where two records disagree.

Look at the floor area. On December 19, 2026 the building register said 3,898.85 m², but the 2021 permit record said 48,348.79 m². The AI can find the difference. It can't decide the reason. A person asks City Hall.

## 3 · A person decides

- This page is for learning. For a contract or a permit, get the official paper from [정부24](https://www.gov.kr) or [세움터](https://www.eais.go.kr).
- The tool doesn't show if a building breaks the rules. An empty space doesn't mean "no problem".
- Use public buildings. Don't look up a friend's home.
