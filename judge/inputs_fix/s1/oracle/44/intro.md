## Related Works

Representation learning is a cornerstone of modern recommender systems, where vectorized embeddings of users and items enable efficient and accurate collaborative filtering \[[25]()\]. While traditional methods such as matrix factorization and adaptive kNN have been widely used, they often lack direct optimization for personalized ranking \[[1](http://arxiv.org/abs/1205.2618)\]. Recent advances in deep learning have introduced more sophisticated approaches, such as Neural Collaborative Filtering (NCF), which leverages multi-layer perceptrons to model user-item interactions \[[2](http://arxiv.org/abs/1708.05031)\]. These models have shown significant improvements over earlier methods, particularly in capturing non-linear relationships \[[2](http://arxiv.org/abs/1708.05031)\].

Graph-based methods have also gained traction in recommendation systems, with models like LightGCN simplifying the design of Graph Convolution Networks (GCNs) by focusing on neighborhood aggregation \[[7](http://arxiv.org/abs/2002.02126)\]. LightGCN achieves substantial improvements over state-of-the-art GCN-based models like NGCF, demonstrating the effectiveness of a simpler architecture \[[7](http://arxiv.org/abs/2002.02126)\]. Similarly, Graph Convolutional Matrix Completion (GC-MC) has been proposed to address matrix completion from the perspective of link prediction on graphs, offering competitive performance on standard benchmarks \[[4](http://arxiv.org/abs/1706.02263)\].

The use of binary representations for efficient inference has been explored in several works. For example, HashNet introduces a novel deep architecture for learning binary hash codes directly from imbalanced similarity data, addressing the ill-posed gradient problem with a continuation method \[[8](http://arxiv.org/abs/1702.00758)\]. Candidate Generation with Binary Codes for Large-Scale Top-N Recommendation (CIGAR) further explores the use of binary embeddings for candidate retrieval, combining preference-preserving binary embeddings with real-valued ranking models to improve Top-N accuracy \[[9](http://arxiv.org/abs/1909.05475)\]. These methods highlight the potential of binary representations for reducing memory usage and computational overhead.

In the context of graph neural networks (GNNs), binary graph neural networks (BGNs) have been proposed to reduce model size and memory footprint by binarizing parameters and activations \[[11](http://arxiv.org/abs/2012.15823)\]. This approach enables significant speedups on embedded devices while maintaining acceptable performance. Additionally, Learning Binarized Graph Representations with Multi-faceted Quantization Reinforcement (BiGeaR) introduces a framework that retains representation informativeness during binarization, achieving up to 40% performance improvements over state-of-the-art quantization-based recommenders \[[12](http://arxiv.org/abs/2206.02115)\]. These works underscore the importance of carefully designing quantization strategies to minimize information loss.

Knowledge distillation has also been applied to GNNs, aiming to transfer knowledge from larger teacher models to smaller student models. For instance, Distilling Knowledge from Graph Convolutional Networks (DistillGCN) proposes a local structure preserving module to enable topology-aware knowledge transfer \[[15](http://arxiv.org/abs/2003.10477)\]. Similarly, On Representation Knowledge Distillation for Graph Neural Networks (G-CRD) introduces a contrastive learning approach to preserve global topology during distillation \[[16](http://arxiv.org/abs/2111.04964)\]. These methods demonstrate that distillation can significantly improve the performance of lightweight GNNs.

In summary, recent works have made significant strides in improving the efficiency and performance of recommendation systems through advanced representation learning, graph-based models, and knowledge distillation techniques. These developments provide a strong foundation for further research in this area.

1. BPR: Bayesian Personalized Ranking from Implicit Feedback \[[1](http://arxiv.org/abs/1205.2618)\]  
2. Neural Collaborative Filtering \[[2](http://arxiv.org/abs/1708.05031)\]  
3. Semi-Supervised Classification with Graph Convolutional Networks \[[3](http://arxiv.org/abs/1609.02907)\]  
4. Graph Convolutional Matrix Completion \[[4](http://arxiv.org/abs/1706.02263)\]  
5. Neural Graph Collaborative Filtering \[[5](http://arxiv.org/abs/1905.08108)\]  
6. Disentangled Graph Collaborative Filtering \[[6](http://arxiv.org/abs/2007.01764)\]  
7. LightGCN: Simplifying and Powering Graph Convolution Network for Recommendation \[[7](http://arxiv.org/abs/2002.02126)\]  
8. HashNet: Deep Learning to Hash by Continuation \[[8](http://arxiv.org/abs/1702.00758)\]  
9. Candidate Generation with Binary Codes for Large-Scale Top-N Recommendation \[[9](http://arxiv.org/abs/1909.05475)\]  
10. A Comprehensive Survey on Graph Neural Networks \[[10](http://arxiv.org/abs/1901.00596)\]  
11. Binary Graph Neural Networks \[[11](http://arxiv.org/abs/2012.15823)\]  
12. Learning Binarized Graph Representations with Multi-faceted Quantization Reinforcement for Top-K Recommendation \[[12](http://arxiv.org/abs/2206.02115)\]  
13. Distilling the Knowledge in a Neural Network \[[13](http://arxiv.org/abs/1503.02531)\]  
14. Knowledge Distillation on Graphs: A Survey \[[14](http://arxiv.org/abs/2302.00219)\]  
15. Distilling Knowledge from Graph Convolutional Networks \[[15](http://arxiv.org/abs/2003.10477)\]  
16. On Representation Knowledge Distillation for Graph Neural Networks \[[16](http://arxiv.org/abs/2111.04964)\]  
17. Distilling Holistic Knowledge with Graph Neural Networks \[[17](http://arxiv.org/abs/2108.05507)\]  
18. FreeKD: Free-direction Knowledge Distillation for Graph Neural Networks \[[18](http://arxiv.org/abs/2206.06561)\]  
19. Deep Hash Distillation for Image Retrieval \[[19](http://arxiv.org/abs/2112.08816)\]  
20. Deep neural networks for youtube recommendations \[[20]()\]  
21. Graph convolutional neural networks for web-scale recommender systems \[[21]()\]  
22. Similarity search in high dimensions via hashing \[[22]()\]  
23. Discrete collaborative filtering \[[23]()\]  
24. Discrete personalized ranking for fast collaborative filtering from implicit feedback \[[24]()\]  
25. Learning binary codes with neural collaborative filtering for efficient recommendation systems \[[25]()\]  
26. Learning to hash with GNNs for recommender systems \[[26]()\]  
27. Towards low-loss 1-bit quantization of user-item representations for top-k recommendation \[[27]()\]  
28. Bi-gcn: Binary graph convolutional network \[[28]()\]  
29. Knowledge distillation improves graph structure augmentation for graph neural networks \[[29]()\]  
30. Fine-grained learning behavior-oriented knowledge distillation for graph neural networks \[[30]()\]
