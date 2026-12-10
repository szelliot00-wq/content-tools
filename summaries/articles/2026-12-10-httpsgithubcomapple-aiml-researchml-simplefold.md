# Simplefold2: Efficient Biomolecular Co-Folding with Transformers

Source: https://github.com/apple-aiml-research/ml-simplefold

## Summary
SimpleFold2 is a biomolecular co-folding model from Apple AIML Research that predicts all-atom 3D structures of proteins, DNA, RNA, and small-molecule ligands using standard transformer blocks — no pair representations, triangle updates, deep MSA encodings, or equivariant modules required. The 3.3B parameter flagship model runs on GPUs via PyTorch or natively on Apple Silicon via MLX, and supports a wide range of input types including SMILES ligands, glycans, and multi-chain complexes. A companion confidence model (SimpleFold2-Confidence, 3.5B) provides per-atom pLDDT, pAE, pDE, and interface scoring.

## Key takeaways
- **Architecture simplicity**: Built entirely from standard attention and MLP blocks, inheriting the efficiency and scaling properties of modern transformers — no AlphaFold-style specialized modules.
- **Multi-molecule support**: Handles proteins, DNA, RNA, CCD ligands (e.g. ATP), SMILES ligands, glycans, and mixed complexes in a single model.
- **Apple Silicon native**: Runs with MLX on Mac; a 3B-parameter prediction on 330 tokens takes ~85 seconds on an M2 Max with 64GB RAM.
- **Model family**: Five structure model sizes (155M–3.3B) plus a separate confidence model, all available via Hugging Face and downloaded on first use.
- **Flexible MSA handling**: Can use unpaired MSAs (from ColabFold or other pipelines), mix MSA and single-sequence chains, or ignore MSAs entirely.
- **Confidence scoring**: The confidence model outputs ranking scores, pTM/ipTM, pAE matrices, and ligand-specific scores, following AlphaFold3/Boltz-2 conventions.
- **Open source**: MIT license for code, separate model license; published as arXiv:2612.08478 by Wang, Dilip, Susskind, and Bautista (Apple).