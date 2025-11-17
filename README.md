# LOTUS playground

LOTUS monkey-patched `pandas.DataFrame` to have a few semantic operators, including `sem_filter`, `sem_join`, `sem_topk`, etc. The way they do it is something like the following. It is a simple way to implement it but since there is no subclass and no type hints, type-checkers like Pylance will complain.

```python
import pandas as pd
from . import _sem_ops  # internal lotus module, not real name

def _sem_filter(self, langex: str, **kwargs):
    # dispatch into LOTUS query engine with `self` as the table
    return lotus_engine.run("sem_filter", df=self, langex=langex, **kw args)

pd.DataFrame.sem_filter = _sem_filter
```

This repo aims to play with these semantic operators and demonstrate how to use them and what new possibilities they enable.

## 1. Semantic Join

[play_sem_join.py](./play_sem_join.py) shows an example to run `sem_join` operator. The result will be like the following.

```text
Join comparisons: 100%|███████████████████████████████████████████████████████████████████████ 12/12 LM Calls [00:04<00:00,  2.83it/s]
                 Course Name             Skill
1        Riemannian Geometry              Math
1        Riemannian Geometry  Computer Science
2          Operating Systems              Math
2          Operating Systems  Computer Science
3               Food Science              Math
4                  Compilers              Math
4                  Compilers  Computer Science
5  Intro to computer science              Math
5  Intro to computer science  Computer Science

=== Usage Statistics ===
Virtual  = Total usage if no caching was used
Physical = Actual usage with caching applied

Virtual Cost:     $0.000133
Physical Cost:    $0.000133
Virtual Tokens:   1,222
Physical Tokens:  1,222
Cache Hits:       0
```

## 2. Semantic Topk

[play_sem_topk.py](./play_sem_topk.py) shows an example to run `sem_topk` operator. The result will be like the following.

```text
Quicksort comparisons: 100%|████████████████████████████████████████████████████████████████████████████████| 3/3 LM calls [00:02<00:00]
Quicksort comparisons: 100%|████████████████████████████████████████████████████████████████████████████████| 1/1 LM calls [00:02<00:00]
                     task                                        description
0      Fix production bug  Critical outage affecting payment processing i...
1  Refactor legacy module  Improve code quality and add tests for an old ...
2        Write LOTUS demo  Create a detailed example showing how to use s...
Quicksort comparisons: 100%|████████████████████████████████████████████████████████████████████████████████| 1/1 LM calls [00:00<00:00]
Quicksort comparisons: 100%|████████████████████████████████████████████████████████████████████████████████| 1/1 LM calls [00:01<00:00]
   owner                 task                                        description
0  Alice    Debug ML pipeline  Investigate frequent training failures on the ...
0    Bob  Customer escalation  Handle an urgent escalation from a key enterpr...
```
