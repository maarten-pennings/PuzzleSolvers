# FrogSwap

I do not know the official name of this puzzle, I call it FrogSwap.

I later found this [link](https://www.primefactorisation.com/frogpuzzle/).


## Introduction

The puzzle (mini game) can come in various sizes ("order"). 
We describe here the size n=2.
The puzzle consists of a board with frogs. 
The board is a grid of n+1+n by 1.
Initially, the first n cells each have a left-to-right frog (`>`).
The next cell, the center one, is empty (`_`).
The last n cells each have a right-to-left frog (`<`).

For size n=2 the initial board is populated as follows

```
>>_<<
```

## Rules

The rules of the game are as follows:

- Frogs can make two kinds of _moves_: either _shift_ or _jump_.
- A left-to-right frog can only shift or jump to the left.
- A right-to-left frog can only shift or jump to the right.
- A frog that has the empty cell directly next to it, can shift to that empty cell.
  For example, the inner frogs can shift to the center: `>>_<<` can lead to `>_><<` or to `>><_<`.
- A frog that has _one_ frog "obstacle" between it and the empty cell, can jump over the obstacle to the empty cell.
  For example, the outer frogs can jump to the center: `>>_<<` can lead to `_>><<` or to `>><<_`.
- When no frog can move any more (following the above rules) the game is over.
- When the game is over and all left-to-right frogs are on the right and all right-to-left frogs are on the left, 
  the game is won. Otherwise you lose. For exmaple, the winning position for the order 2 game is `<<_>>`.

## Solver

I have written a [solver](application.py) in Python.

## Solution 

I saved the solution for the game of [order 2](solution2.txt) and [order 3](solution3.txt).

(end)
