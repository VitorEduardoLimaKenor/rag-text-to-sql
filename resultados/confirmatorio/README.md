# Records of the final experiment (November 14–15, 2026)

These files hold every answer of the final experiment and support Chapters 5 and 6 of the thesis.

| File | Content |
|---|---|
| `analise-test-a99f7394fedc945b.json` | Test analysis: the source of the tables and figures in Chapter 5 |
| `artifacts/manifest.json` | Questions in both languages, reference queries and data split |
| `artifacts/runs-v2/*-val-*.jsonl` | Validation answers (275 questions × 5 strategies × 2 languages) |
| `artifacts/runs-v2/*-test-*.jsonl` | Test answers (471 questions × 5 strategies × 2 languages) |
| `artifacts/custo/` | Response time, measured one question at a time |
| `artifacts/cache/rascunhos-v2.jsonl` | Draft queries used by structural reranking |
| `artifacts/analise/analise-val-*.json` | Validation analysis |
| `artifacts/congelamento.json` | Settings and analysis plan, frozen before the test was opened |
| `artifacts/leakage_report.json` | Check that no test question leaked into the examples |
| `artifacts/estratos_literais.json` | Which questions have translated values |
| `SHA256SUMS.txt` | Checksums |

## Strategy names

The records were saved with short codes and were not edited afterwards:

| Code | Strategy |
|---|---|
| `C0` | No examples |
| `C1` | Fixed examples |
| `C2` | Question retrieval |
| `C3` | Masked question retrieval |
| `C4` | Structural reranking |

## Code version

The records name the revision `ff4abc8`. The commit messages of this repository were edited later, which changed the commit IDs but not the files: the same code is now commit `c3e456f` (both have the Git tree `3d5d760`).

## Redo the analysis

With the Spider databases in `data/spider`:

```bash
python scripts/analise_local.py resultados/confirmatorio/artifacts data/spider test analise-test.json
python scripts/tabelas_cap5.py resultados/confirmatorio/artifacts/analise/analise-val-a99f7394fedc945b.json analise-test.json <output>
```

## Data license

English questions, reference queries and databases come from Spider 1.0 (Yu et al., 2018). The Portuguese questions come from José and Cozman (2021), `Marchanjo/spider-pt`. Both are under CC BY-SA 4.0, and so are the files in this folder.
