# Neural Deformable Optimizer: a learned iterative solver for cloth simulation

Source: https://zhoujingyu.com/nedo/

## Summary
Neural Deformable Optimizer (NeDO) is a learned iterative solver for cloth simulation, developed jointly by Dalian University of Technology and NVIDIA. It replaces traditional numerical solvers with a small (~110K parameter) neural network trained unsupervised in under 2 hours on single-layer garment data. NeDO achieves faster-than-real-time performance while guaranteeing zero penetrations, and generalizes without retraining to multi-layer garments, robotic manipulation, volumetric bodies, novel energy formulations, and topological changes.

## Key takeaways
- **Dramatic speed advantage**: NeDO reaches a residual two orders of magnitude lower than VBD and four orders lower than Newton in the same wall-clock time, achieving 64.98 FPS on a two-layer 45K-triangle outfit versus competitors topping out around 12 FPS.
- **Fully unsupervised training**: The incremental potential itself serves as the training loss — no ground-truth simulation data or teacher solver is needed. Training takes only 98 minutes on a single RTX 4090.
- **Tiny and efficient model**: At ~110K parameters, NeDO is 50–1,000x smaller than competing learned simulators (e.g., ClothTransformer has 140.9M parameters and requires 300+ hours to train).
- **Zero penetrations guaranteed**: Unlike one-shot learned simulators that accumulate hundreds to thousands of intersections per frame, NeDO interleaves penetration-truncation techniques with its learned iterations to remain penetration-free.
- **Strong generalization**: Trained only on single-layer garments, NeDO generalizes out-of-the-box to multi-layer outfits, robotic cloth manipulation, unseen energy formulations (stitching, plasticity), volumetric soft bodies, and topological changes like tearing.
- **Accuracy-speed tradeoff**: More iterations yield higher accuracy — a small iteration budget runs fast, while a sufficient budget reaches full numerical convergence, giving users explicit control over the tradeoff.
- **Rapid community adoption**: Within two days of release (December 6, 2026), the community ported NeDO to WebGPU, Rust/Vulkan, Apple Silicon (MLX/Metal), Blender add-ons, Snapchat Lens Studio AR, and game engines.