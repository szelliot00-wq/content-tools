# Neutrino-2: Frontier 26B Reasoning in 4.8 GB

Source: https://www.fermionresearch.com/research/neutrino-2/

## Summary
Fermion Research has released Neutrino-2, a 26.4-billion-parameter reasoning model compressed 11× down to 4.8 GB using sub-2-bit quantization. Built on Thinking Machines Lab's Inkling-2-Mini, it retains 98.8% of its full-precision counterpart's accuracy across nine benchmarks while running at over 100 tokens/second on a fanless 16 GB MacBook Air. It ships with Fermion Collider, an Apache-2.0 open-source agent interface, and a new KV-cache compression system called Fermion-KV that fits the full 131K context window in 6.3 GB of RAM.

## Key takeaways
- **Extreme compression without accuracy collapse**: 26.4B parameters shrunk to 4.8 GB (11× smaller than 16-bit), retaining 98.8% accuracy — the highest base-model accuracy retention in the sub-2-bit class.
- **Highest intelligence density of any open model**: 16.8 points per GB on MMLU-Pro + GPQA-Diamond, beating models up to 142× its size (including 675B Mistral-Large-3).
- **Beats its full-size counterpart on select benchmarks**: Ties on MATH-500, outperforms the 19.5 GB official release on HumanEval+, BFCL function calling, and 11-language MGSM.
- **Fast on consumer hardware**: 102.1 tok/s sustained (up to 150 tok/s peak) on a fanless 16 GB Apple M5 MacBook Air via a custom 131 MB speculative decoding head; 17.3 tok/s on CPU alone — faster than several rivals running on the full GPU.
- **Enterprise-scale throughput**: 2,073 tokens/second on a single NVIDIA H100 at batch 288, using 78 GiB of GPU memory.
- **Fermion-KV**: A new KV-cache compression algorithm that holds the full 131,072-token context in just 6.3 GB total RAM, with 1.35–1.85× speed improvements over uncompressed FP16 at 65K context.
- **Zero repetition loops**: Completed all 11,689 evaluation prompts without a single reasoning loop, unlike the official model, which warns of this issue.
- **Open and local**: Weights available on Hugging Face under Fermion Community License 1.1; Collider agent interface is Apache-2.0; installable via `pip install -U fermion-research`.