## Related Works

Maximum Inner Product Search (MIPS) has been extensively studied in recent years due to its critical role in machine learning and information retrieval, especially in high-dimensional data applications \[[1](http://arxiv.org/abs/1405.5869)\]. Traditional approaches to MIPS either rely solely on inner product (IP) similarity, which can suffer from local optima and redundant computations \[[1](http://arxiv.org/abs/1405.5869)\], or transform the problem into a nearest neighbor search (NNS) under the Euclidean metric, which often leads to topology distortion and information loss \[[1](http://arxiv.org/abs/1405.5869)\]. While these two paradigms have been widely explored, recent research suggests that the distinction between IP and Euclidean metrics is not inherently binary \[[1](http://arxiv.org/abs/1405.5869)\]. Instead, integrating both metrics in the design of indexing and search algorithms can significantly enhance MIPS performance \[[1](http://arxiv.org/abs/1405.5869)\].

Several methods have been proposed to address the challenges of MIPS. Asymmetric LSH (ALSH) was introduced to convert the problem of approximate MIPS into an approximate near neighbor search, enabling sublinear time algorithms \[[2](http://arxiv.org/abs/1509.01469)\]. This approach was later improved by introducing a new transformation that converts MIPS into a cosine similarity search, leveraging signed random projections \[[3](http://arxiv.org/abs/1410.5410)\]. Additionally, quantization-based approaches have been developed to approximate inner product search by decomposing vectors into subspaces and minimizing quantization error \[[4](http://arxiv.org/abs/1610.03317)\]. These methods avoid the need for higher-dimensional feature space augmentation, improving both efficiency and accuracy \[[4](http://arxiv.org/abs/1610.03317)\].

Graph-based approaches have also gained traction for MIPS. The inner-product navigable small world graph (ip-NSW) represents a state-of-the-art method, achieving an order of magnitude speedup over baseline methods \[[5](http://arxiv.org/abs/1909.13459)\]. However, ip-NSW exhibits strong norm bias, where large norm items dominate search results \[[5](http://arxiv.org/abs/1909.13459)\]. To address this, ip-NSW+ was introduced, combining angular and inner-product proximity graphs to improve robustness and performance \[[5](http://arxiv.org/abs/1909.13459)\]. Similarly, the norm-adjusted proximity graph (NAPG) was proposed to enhance graph-based indexing by incorporating norm-aware adjustments during construction \[[7](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\].

Clustering-based methods, such as spherical $k$-means, have also been explored for approximate MIPS, offering competitive performance compared to LSH-based methods \[[8](http://arxiv.org/abs/1507.05910)\]. Furthermore, product quantization has been applied to approximate nearest neighbor search, with extensions to MIPS by incorporating score-aware loss functions \[[17](https://www.semanticscholar.org/paper/23cff8ecfc5feb4208dbb90ff3fa7a6adb214e9c)\]. These methods, while effective, often suffer from distortion errors or data distribution imbalances \[[19](https://www.semanticscholar.org/paper/865488b467250ceb85bb59d35b8d4fb4f10ae421)\].

Recent work has also focused on budgeted MIPS, where the goal is to find the best approximate top-k results under a computational budget \[[15](http://arxiv.org/abs/1908.08656)\]. Algorithms like Greedy-MIPS and wedge sampling have been proposed to handle this scenario, achieving high precision while maintaining efficiency \[[15](http://arxiv.org/abs/1908.08656)\]. Additionally, diversity-aware approaches have been introduced to ensure that search results are both relevant and diverse, addressing a key limitation of traditional MIPS methods \[[16](https://www.semanticscholar.org/paper/92fb60fde7aa7c94a22571dec416d4a795548f67)\].

In summary, while various methods have been proposed to address the challenges of MIPS, the integration of IP and Euclidean metrics in indexing and search algorithms remains a promising direction for improving performance and adaptability \[[1](http://arxiv.org/abs/1405.5869)\].

**References**

1. \[[1](http://arxiv.org/abs/1405.5869)\] Asymmetric LSH (ALSH) for Sublinear Time Maximum Inner Product Search (MIPS)  
2. \[[2](http://arxiv.org/abs/1509.01469)\] Quantization based Fast Inner Product Search  
3. \[[3](http://arxiv.org/abs/1410.5410)\] Improved Asymmetric Locality Sensitive Hashing (ALSH) for Maximum Inner Product Search (MIPS)  
4. \[[4](http://arxiv.org/abs/1610.03317)\] Quantization based Fast Inner Product Search  
5. \[[5](http://arxiv.org/abs/1909.13459)\] Understanding and Improving Proximity Graph based Maximum Inner Product Search  
6. \[[6](http://arxiv.org/abs/1202.6101)\] Maximum inner-product search using cone trees  
7. \[[7](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\] Norm Adjusted Proximity Graph for Fast Inner Product Retrieval  
8. \[[8](http://arxiv.org/abs/1507.05910)\] Clustering is Efficient for Approximate Maximum Inner Product Search  
9. \[[9](https://www.semanticscholar.org/paper/386854741f828d30e25a5e01d75e3363d49cad1e)\] Indexable Probabilistic Matrix Factorization for Maximum Inner Product Search  
10. \[[10](http://arxiv.org/abs/1809.08782)\] Norm-Ranging LSH for Maximum Inner Product Search  
11. \[[11](https://www.semanticscholar.org/paper/f2171bc79fb72693f60c8e6b0dd547f7d4f850ac)\] Non-metric Similarity Graphs for Maximum Inner Product Search  
12. \[[12](https://www.semanticscholar.org/paper/4d0dce74babcf393b5a4cbcb11c89ccca6a3b92b)\] On Efficient Retrieval of Top Similarity Vectors  
13. \[[13](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\] To Index or Not to Index: Optimizing Exact Maximum Inner Product Search  
14. \[[14](https://www.semanticscholar.org/paper/4748d22348e72e6e06c2476486afddbc76e5eca7)\] Product Quantization for Nearest Neighbor Search  
15. \[[15](http://arxiv.org/abs/1908.08656)\] Revisiting Wedge Sampling for Budgeted Maximum Inner Product Search  
16. \[[16](https://www.semanticscholar.org/paper/92fb60fde7aa7c94a22571dec416d4a795548f67)\] Categorical Diversity-Aware Inner Product Search  
17. \[[17](https://www.semanticscholar.org/paper/23cff8ecfc5feb4208dbb90ff3fa7a6adb214e9c)\] Anisotropic Additive Quantization for Fast Inner Product Search  
18. \[[18](http://arxiv.org/abs/2402.13858)\] Diversity-Aware k-Maximum Inner Product Search Revisited  
19. \[[19](https://www.semanticscholar.org/paper/865488b467250ceb85bb59d35b8d4fb4f10ae421)\] Accurate and Fast Asymmetric Locality-Sensitive Hashing Scheme for Maximum Inner Product Search  
20. \[[20](http://arxiv.org/abs/2309.09013)\] Bridging Dense and Sparse Maximum Inner Product Search  
21. \[[21](http://arxiv.org/abs/1812.06360)\] A Bandit Approach to Maximum Inner Product Search  
22. \[[22](https://www.semanticscholar.org/paper/87bfc511e4ef4a8aeddad903b06036dbe7177625)\] Solving Diversity-Aware Maximum Inner Product Search Efficiently and Effectively  
23. \[[23](https://www.semanticscholar.org/paper/7485185261e4caff81038806833c46be7f6584a3)\] FARGO: Fast Maximum Inner Product Search via Global Multi-Probing  
24. \[[24](http://arxiv.org/abs/2201.09290)\] Reinforcement Routing on Proximity Graph for Efficient Recommendation
