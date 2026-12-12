## Related Works

Protein dynamics are essential for understanding biological functions and properties, yet traditional methods for studying these dynamics rely on computationally expensive molecular dynamics (MD) simulations \[[1](http://arxiv.org/abs/2004.13167)\]. Recent advances in generative modeling have introduced more efficient approaches for protein structure prediction and conformation sampling, particularly through denoising diffusion models \[[2](http://arxiv.org/abs/2411.08154)\]. These models learn distributions over crystallographic structures, enabling accurate and rapid conformational sampling. However, integrating physical supervision into data-driven approaches remains a challenge, as standard energy-based objectives often result in intractable optimization \[[3](http://arxiv.org/abs/2402.10433)\].

Several studies have explored the use of energy-based models for protein conformation prediction. For instance, an energy-based model (EBM) was proposed to predict protein conformations at the atomic scale, achieving performance comparable to the Rosetta energy function \[[4](http://arxiv.org/abs/1510.05682)\]. Additionally, energy-based graph convolutional networks (EGCN) have been developed to score protein docking models by learning generalized interaction energies from graph data \[[5](http://arxiv.org/abs/1501.03971)\]. These models incorporate physical principles and improve the ranking of near-native docked models \[[6](http://arxiv.org/abs/2403.14088)\].

Efforts to enhance the accuracy of generative models have also focused on incorporating physical simulations. A few-shot conformation sampler was introduced, which integrates molecular dynamics (MD) simulations in a tractable manner to fine-tune generative models \[[7](http://arxiv.org/abs/2307.02170)\]. This approach improves the accuracy of conformation sampling while maintaining computational efficiency \[[8](http://arxiv.org/abs/1912.12476)\]. Similarly, a force-guided SE(3) diffusion model, ConfDiff, was proposed to generate protein conformations with high fidelity by incorporating physical prior knowledge \[[9](http://arxiv.org/abs/2306.01824)\].

Another approach, Structure Language Modeling (SLM), has been introduced as a novel framework for efficient protein conformation generation. SLM uses a discrete variational auto-encoder to encode protein structures into a latent space, followed by conditional language modeling to capture sequence-specific conformation distributions \[[10](http://arxiv.org/abs/1511.08097)\]. This method enables more efficient and interpretable exploration of diverse conformational modes \[[11](http://arxiv.org/abs/2505.16896)\].

The integration of physical principles into generative models has also been explored through the development of EigenFold, a diffusion generative modeling framework that samples a distribution of structures from a given protein sequence \[[12](http://arxiv.org/abs/1404.1556)\]. EigenFold models the structure as a system of harmonic oscillators, naturally inducing a cascading-resolution generative process \[[13](http://arxiv.org/abs/2410.18403)\].

In addition, the use of autoregressive models for simultaneous modeling of protein conformation and dynamics has been proposed. ConfRover, an autoregressive model, learns protein conformation and dynamics from MD trajectories, supporting both time-dependent and time-independent sampling \[[14](http://arxiv.org/abs/2304.02198)\]. This model uses a modular architecture comprising an encoding layer, a temporal module, and an SE(3) diffusion model \[[15](http://arxiv.org/abs/2505.17478)\].

These approaches highlight the ongoing efforts to improve the physical plausibility of generated protein structures by integrating physical supervision into data-driven generative models. The proposed Energy-based Alignment (EBA) method builds upon these advancements by aligning generative models with feedback from physical models, enabling efficient calibration of conformational states based on energy differences \[[16]()\].

### References

1. \[[1](http://arxiv.org/abs/2004.13167)\] Document 2: Fast sampling of protein conformational dynamics  
2. \[[2](http://arxiv.org/abs/2411.08154)\] Document 6: Protein Conformation Generation via Force-Guided SE(3) Diffusion Models  
3. \[[3](http://arxiv.org/abs/2402.10433)\] Document 1: Energy-based models for atomic-resolution protein conformations  
4. \[[4](http://arxiv.org/abs/1510.05682)\] Document 1: Energy-based models for atomic-resolution protein conformations  
5. \[[5](http://arxiv.org/abs/1501.03971)\] Document 8: Energy-based Graph Convolutional Networks for Scoring Protein Docking Models  
6. \[[6](http://arxiv.org/abs/2403.14088)\] Document 8: Energy-based Graph Convolutional Networks for Scoring Protein Docking Models  
7. \[[7](http://arxiv.org/abs/2307.02170)\] Document 3: Fusing Neural and Physical: Augment Protein Conformation Sampling with Tractable Simulations  
8. \[[8](http://arxiv.org/abs/1912.12476)\] Document 3: Fusing Neural and Physical: Augment Protein Conformation Sampling with Tractable Simulations  
9. \[[9](http://arxiv.org/abs/2306.01824)\] Document 6: Protein Conformation Generation via Force-Guided SE(3) Diffusion Models  
10. \[[10](http://arxiv.org/abs/1511.08097)\] Document 13: Structure Language Models for Protein Conformation Generation  
11. \[[11](http://arxiv.org/abs/2505.16896)\] Document 13: Structure Language Models for Protein Conformation Generation  
12. \[[12](http://arxiv.org/abs/1404.1556)\] Document 14: EigenFold: Generative Protein Structure Prediction with Diffusion Models  
13. \[[13](http://arxiv.org/abs/2410.18403)\] Document 14: EigenFold: Generative Protein Structure Prediction with Diffusion Models  
14. \[[14](http://arxiv.org/abs/2304.02198)\] Document 15: Simultaneous Modeling of Protein Conformation and Dynamics via Autoregression  
15. \[[15](http://arxiv.org/abs/2505.17478)\] Document 15: Simultaneous Modeling of Protein Conformation and Dynamics via Autoregression  
16. \[[16]()\] Document 20: BindEnergyCraft: Casting Protein Structure Predictors as Energy-Based Models for Binder Design
