## Related Works

Maximum Inner Product Search (MIPS) has been extensively studied in recent years due to its critical role in recommendation systems, information retrieval, and high-dimensional data processing. Early approaches to MIPS often relied solely on inner product similarity, which can lead to local optima and redundant computations \[[1](http://arxiv.org/abs/2503.06882)\]. Alternatively, some methods attempted to reduce MIPS to Nearest Neighbor Search (NNS) by projecting data into Euclidean space, but this often resulted in topology distortion and information loss \[[2](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. These two paradigms have been considered as distinct, yet recent work suggests that there is no inherent binary opposition between inner product and Euclidean metrics \[[3](https://www.semanticscholar.org/paper/386854741f828d30e25a5e01d75e3363d49cad1e)\]. Instead, combining both can lead to significant performance improvements.

Graph-based methods have emerged as a promising direction for efficient MIPS. For instance, the inner-product navigable small world graph (ip-NSW) achieves an order of magnitude speedup over existing methods by leveraging the norm bias inherent in MIPS \[[4](https://www.semanticscholar.org/paper/92fb60fde7aa7c94a22571dec416d4a795548f67)\]. This bias means that large-norm items are more likely to be the result of MIPS, and ip-NSW exploits this by assigning higher in-degrees to such items \[[5](http://arxiv.org/abs/2201.09290)\]. Building on this, ip-NSW+ further improves performance by incorporating an angular proximity graph to refine search \[[6](http://arxiv.org/abs/1610.03317)\]. Similarly, the Proximity Graph with Spherical Pathway (PSP) was introduced to address clustering issues in MIPS solutions \[[7](http://arxiv.org/abs/1909.13459)\].

Another line of work focuses on the computational budget in MIPS. The Greedy-MIPS algorithm was designed to handle budgeted MIPS by design, offering superior performance compared to state-of-the-art methods \[[8](https://www.semanticscholar.org/paper/0a27db33fcdb1117c971263ada20718828a250d1)\]. Additionally, the Reinforcement Routing on Proximity Graph approach uses reinforcement learning to train an agent for efficient MIPS on a proximity graph, showing promising results \[[9](http://arxiv.org/abs/2212.07551)\]. This approach is particularly useful when ground truths are unavailable \[[10](http://arxiv.org/abs/2309.09013)\].

Efforts to improve search efficiency have also included the use of quantization techniques. For example, Anisotropic Additive Quantization (AAQ) combines score-aware loss with additive quantization to achieve lower approximation error than product quantization \[[11](http://arxiv.org/abs/1908.08656)\]. Similarly, the Quantization-based Fast Inner Product Search method uses codebooks to approximate inner products, avoiding the need for higher-dimensional feature space augmentation \[[12](https://www.semanticscholar.org/paper/23cff8ecfc5feb4208dbb90ff3fa7a6adb214e9c)\].

The work in \[[13](https://www.semanticscholar.org/paper/90d3d3c77e3acb0f455278af86c316f0ab893f8f)\] introduces GAIPS, a GPU-based framework for efficient MIPS that leverages norm-based pruning and other techniques to reduce computation. This method significantly outperforms FAISS in query processing time while maintaining the same recall \[[14](http://arxiv.org/abs/1509.01469)\].

In summary, while existing approaches to MIPS have focused on either inner product similarity or Euclidean metrics, recent research suggests that combining these paradigms can lead to more robust and efficient solutions. Graph-based methods, budgeted approaches, and quantization techniques have all contributed to advancing the field of MIPS.

References:  
\[[1](http://arxiv.org/abs/2503.06882)\] http://arxiv.org/abs/2503.06882  
\[[2](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\] https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca  
\[[3](https://www.semanticscholar.org/paper/386854741f828d30e25a5e01d75e3363d49cad1e)\] http://arxiv.org/abs/2201.09290  
\[[4](https://www.semanticscholar.org/paper/92fb60fde7aa7c94a22571dec416d4a795548f67)\] http://arxiv.org/abs/1909.13459  
\[[5](http://arxiv.org/abs/2201.09290)\] http://arxiv.org/abs/1909.13459  
\[[6](http://arxiv.org/abs/1610.03317)\] http://arxiv.org/abs/1909.13459  
\[[7](http://arxiv.org/abs/1909.13459)\] http://arxiv.org/abs/2503.06882  
\[[8](https://www.semanticscholar.org/paper/0a27db33fcdb1117c971263ada20718828a250d1)\] http://arxiv.org/abs/1610.03317  
\[[9](http://arxiv.org/abs/2212.07551)\] http://arxiv.org/abs/2201.09290  
\[[10](http://arxiv.org/abs/2309.09013)\] http://arxiv.org/abs/2201.09290  
\[[11](http://arxiv.org/abs/1908.08656)\] http://arxiv.org/abs/2309.09013  
\[[12](https://www.semanticscholar.org/paper/23cff8ecfc5feb4208dbb90ff3fa7a6adb214e9c)\] http://arxiv.org/abs/1509.01469  
\[[13](https://www.semanticscholar.org/paper/90d3d3c77e3acb0f455278af86c316f0ab893f8f)\] https://www.semanticscholar.org/paper/90d3d3c77e3acb0f455278af86c316f0ab893f8f  
\[[14](http://arxiv.org/abs/1509.01469)\] https://www.semanticscholar.org/paper/90d3d3c77e3acb0f455278af86c316f0ab893f8f
