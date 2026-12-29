<h1 align="center">RAG for Text-to-SQL 🔎</h1>

![From a question to a SQL query](docs/img/overview.png)

# About the project
This project turns questions written in plain language into SQL queries, using a language model.

Language models get more queries right when the prompt includes a few solved examples (a question and its SQL). But **which examples should we show?** This project compares five ways of choosing them, in **Brazilian Portuguese and English**.

It is my Computer Science undergraduate thesis at UTFPR (Brazil, 2026), *A RAG Framework with Example Retrieval for Text-to-SQL*, advised by Prof. Thiago França Naves at the LAMIA lab.

# The five strategies

| Strategy | Which examples go into the prompt |
|---|---|
| **No examples** | None. The model only sees the database schema |
| **Fixed examples** | Always the same examples from that database |
| **Question retrieval** | Examples whose questions are most similar to the user's question |
| **Masked question retrieval** | Same as above, but numbers, dates and quoted values are hidden before comparing |
| **Structural reranking** | The model drafts a query first, and examples with a similar SQL structure move up |

# Results
The test used **471 questions** from the [Spider](https://yale-lily.github.io/spider) dataset, over 17 databases, each one in both languages. A query is correct when it returns the right result in the database.

![Accuracy of each strategy](docs/img/accuracy.png)

**What I found:**
- **Retrieving examples works.** In Portuguese, accuracy went from `66.9%` with no examples to `75.6%` with masked question retrieval.
- **The simple approach is enough.** Structural reranking reached `76.0%`, a difference too small to call an improvement over question retrieval (`74.7%`), and it takes almost twice as long (4.4 s against 2.3 s per question).
- **Portuguese is harder mainly because of translated values.** The question says "Contabilidade", but the database stores "Accounting". Without translated values, the two languages are close:

![Accuracy with and without translated values](docs/img/translated_values.png)

# Technologies
- **Language model:** Qwen2.5-Coder-7B-Instruct (4-bit), running on a Google Colab T4 GPU
- **Embeddings:** multilingual-e5-base
- **Vector database:** Qdrant
- **SQL parsing and execution:** sqlglot and SQLite
- **Evaluation:** official Spider evaluator, McNemar test and bootstrap confidence intervals

# How to run
You need Python 3.11 or newer.

```bash
git clone https://github.com/VitorEduardoLimaKenor/rag-text-to-sql.git
cd rag-text-to-sql
pip install -e ".[hf,dev]"
python -m nltk.downloader punkt_tab
pytest
```

To see the results without a GPU, redraw the figures on this page from the saved records:

```bash
pip install matplotlib
python scripts/figuras/readme.py resultados/confirmatorio/analise-test-a99f7394fedc945b.json docs/img
```

To run the full experiment, open [`notebooks/confirmatorio.ipynb`](notebooks/confirmatorio.ipynb) on Google Colab. The [technical guide](docs/guia-tecnico.md) (in Portuguese) covers the data, the commands and the evaluation.

# Project structure
```
src/tcc_rag/    framework code: retrieval, prompt, generation and evaluation
configs/        experiment settings
notebooks/      Google Colab notebooks
resultados/     saved records of every question in the final experiment
scripts/        tables and figures of the thesis
tests/          automated tests
```

# Credits
The questions and databases come from Spider (Yu et al., 2018), and the Portuguese translation from José and Cozman (2021), both under CC BY-SA 4.0. The files in `resultados/` follow the same license.

The code is under the [MIT license](LICENSE). The official Spider evaluator in `src/tcc_rag/evaluation/_spider_oficial/` keeps its own license.
