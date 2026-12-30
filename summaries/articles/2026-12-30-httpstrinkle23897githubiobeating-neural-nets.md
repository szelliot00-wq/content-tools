# Beating Neural Nets with Code

Source: https://trinkle23897.github.io/beating-neural-nets/

## Summary
The article by Jiayi Weng argues that "Heuristic Learning" (HL) — using AI coding agents to iteratively write and refine pure code policies, without neural networks or gradient descent — can match or beat landmark neural network results. Using Google's 6.3 Astra coding agent, the author produced an ImageNet classifier (66.0% top-1) that beats AlexNet (56.5%), a Go player reaching ~1,290 Elo through self-play in ~2,000 lines of C++, and heuristic policies that outperform deep RL on most of 104 Atari games and 11 MuJoCo tasks. The author speculates that neural networks may be a transitional technology, and that a sufficiently capable coding agent could eventually produce a "Heuristic AGI" — general intelligence expressed entirely in explicit code.

## Key takeaways
- **HL beat AlexNet on ImageNet without neural nets:** A Fisher vectors + ridge regression classifier written by 6.3 Astra scored 66.0% top-1, beating AlexNet's 56.5% with no gradient descent at any stage.
- **HL outperformed deep RL on most Atari/MuJoCo benchmarks:** Heuristic policies won 53/57 Atari comparisons vs. the author's prior best, and 7/11 MuJoCo tasks vs. a trained neural policy baseline.
- **HL produced a ~1,290 Elo Go player in 300 iterations:** Starting from scratch, a C++ player trained only on its own self-play (no neural net) won 75% of held-out games against Pachi 500, surpassing 6.3 Astra playing directly (~920 Elo).
- **Neural networks may be a workaround for scarce human intelligence:** The author frames NNs as an economical way to encode rules from data; as coding agents grow smarter, explicit code may express those rules more directly and efficiently.
- **Heuristic AGI is a plausible long-term path:** The author proposes that a first neural-net AGI could be used to build a Heuristic AGI from scratch — one that runs faster iteration cycles, supports continual learning without catastrophic forgetting, and may be easier to align because its behavior is inspectable code.
- **Model size can be surprisingly small:** The CIFAR-100 HL classifier achieved 72.07% top-1 in just 1.62 MB of code and learned rules, beating ResNet-20 (69.06%).
- **Robotics application demonstrated:** 365 bytes of Python caught and spun a pen for 60 seconds with 89.2% success, and adapted to a 10%-thicker pen in 1.3 seconds — illustrating HL as an on-the-fly policy cache for physical tasks.