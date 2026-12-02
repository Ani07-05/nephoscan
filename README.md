# nephoscan

Two checks for code you are about to ship.

1. **`nephoscan risk`**: rank commits by how likely they are to introduce a vulnerability, so reviewers read the
   riskiest first. Calibrated ML model with abstention ("high / uncertain / low").
2. **`nephoscan public-env`**: find secrets exposed through client-side env prefixes (`NEXT_PUBLIC_`, `VITE_`,
   `PUBLIC_`, ...). Those variables are inlined into the browser bundle, so a secret set that way leaks without
   ever being hardcoded.

## Install
```bash
pip install -e .
```

## Use
```bash
nephoscan public-env .                          # scan env files, configs, client code
nephoscan public-env . --bundle .next --fail    # also search the built output; exit 1 on MEDIUM or worse

nephoscan risk data build -e PyPI -o corpus.jsonl --max-repos 45   # label commits from OSV advisories
nephoscan risk train corpus.jsonl                                  # train, calibrate, evaluate
nephoscan risk score origin/main..HEAD                             # rank a branch
```

## Docker
```bash
docker run --rm -v "$PWD:/work:ro" ghcr.io/ani07-05/nephoscan public-env . --bundle .next --fail
docker run --rm -v "$PWD:/repo:ro" -v ~/.cache/nephoscan/risk-model:/home/scanner/model:ro \
  ghcr.io/ani07-05/nephoscan risk score origin/main..HEAD --repo /repo --model /home/scanner/model
```
`risk score` needs a trained model (see Use); `public-env` needs nothing else.

## Results
28 held-out repositories, 3 seeds, PR-AUC with 95% CIs over repositories (chance 0.167):

| Scorer | PR-AUC |
|---|---|
| age (no code) | 0.20 [0.19, 0.23] |
| keyword | 0.38 [0.34, 0.42] |
| churn | 0.43 [0.39, 0.46] |
| model | 0.51 [0.47, 0.55] |

Labels come from SZZ blame on advisory fix commits and have **not been audited yet**; read
[docs/REPORT.md](docs/REPORT.md) for the evaluation design, the age confound found and removed, and limitations.
Method details and training: [docs/RISK.md](docs/RISK.md).
