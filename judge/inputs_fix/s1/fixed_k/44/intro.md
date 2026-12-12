## Related Works

Representation learning is a cornerstone of modern recommender systems, enabling efficient user-item matching through vectorized embeddings \[[10](http://arxiv.org/abs/1502.04163)\]. However, the computational and memory costs of these embeddings can be prohibitive for real-time applications. To address this, binarization techniques have emerged as a promising approach, converting dense embeddings into compact binary representations \[[3](http://arxiv.org/abs/1803.09065)\]. This strategy not only reduces memory usage but also accelerates inference, making it suitable for resource-constrained environments \[[15](http://arxiv.org/abs/1611.01600)\]. 

Existing binarization methods primarily focus on numerical quantization, often at the expense of information retention \[[15](http://arxiv.org/abs/1611.01600)\]. This leads to performance degradation, as the loss of precision can negatively impact recommendation accuracy \[[3](http://arxiv.org/abs/1803.09065)\]. To mitigate this, recent work has explored the integration of graph-based models to enhance the binarization process \[[1](http://arxiv.org/abs/1906.01829)\]. For instance, Binarized Collaborative Filtering with Distilling Graph Convolutional Networks (BGCN) introduces a framework that distills ranking information from GCNs into binarized collaborative filtering, using stochastic penalties to convert binary optimization into continuous optimization \[[1](http://arxiv.org/abs/1906.01829)\]. This approach allows for efficient optimization using standard solvers like SGD and Adam \[[1](http://arxiv.org/abs/1906.01829)\].

Another line of research focuses on learning vector representations of users and items through graph structures, capturing collaborative signals more effectively \[[2](http://arxiv.org/abs/1905.08108)\]. Neural Graph Collaborative Filtering (NGCF) explicitly integrates user-item interactions into the embedding process by propagating embeddings on the bipartite graph, enabling high-order connectivity modeling \[[2](http://arxiv.org/abs/1905.08108)\]. Similarly, Multi-Graph Convolution Collaborative Filtering (Multi-GCCF) extends this idea by incorporating multiple graphs—user-user, item-item, and user-item—to better capture proximal information \[[4](http://arxiv.org/abs/2001.00267)\]. These models demonstrate that leveraging graph structures can significantly improve the quality of learned embeddings \[[4](http://arxiv.org/abs/2001.00267)\].

In addition to graph-based methods, some studies have explored the use of autoencoders for binarizing word embeddings while preserving semantic information \[[3](http://arxiv.org/abs/1803.09065)\]. This approach, known as Near-lossless Binarization of Word Embeddings, reduces vector size by 97% while maintaining 92% of original accuracy \[[3](http://arxiv.org/abs/1803.09065)\]. This principle has also been applied to collaborative filtering, where binarized embeddings can be used to reduce computational overhead without sacrificing performance \[[15](http://arxiv.org/abs/1611.01600)\].

Furthermore, recent work has investigated the use of graph signal processing (GSP) to improve item representations in collaborative filtering \[[18](http://arxiv.org/abs/2505.11552)\]. GSPRec, for example, incorporates item-item proximity derived from user interaction ordering, enhancing the spectral representation of items and improving recommendation accuracy \[[18](http://arxiv.org/abs/2505.11552)\]. This approach highlights the importance of capturing both local and global structures in user-item interactions \[[18](http://arxiv.org/abs/2505.11552)\].

Finally, the issue of over-correlation in graph neural networks has been addressed in several studies, which highlight the need for explicit mitigation strategies to preserve the diversity of user and item embeddings \[[19](http://arxiv.org/abs/2403.17416)\]. These findings align with the motivations behind the proposed BiGeaR++ framework, which introduces fine-grained inference distillation and embedding sample synthesis to enhance performance \[[1](http://arxiv.org/abs/1906.01829)\].

1. Binarized Collaborative Filtering with Distilling Graph Convolutional Networks \[[1](http://arxiv.org/abs/1906.01829)\]  
2. Neural Graph Collaborative Filtering \[[2](http://arxiv.org/abs/1905.08108)\]  
3. Near-lossless Binarization of Word Embeddings \[[3](http://arxiv.org/abs/1803.09065)\]  
4. Multi-Graph Convolution Collaborative Filtering \[[4](http://arxiv.org/abs/2001.00267)\]  
5. Graph-less Collaborative Filtering \[[8](http://arxiv.org/abs/2303.08537)\]  
6. Collaborative Filtering with Graph-Based Implicit Feedback \[[9](http://arxiv.org/abs/1803.03502)\]  
7. A Distributional Representation Model For Collaborative Filtering \[[10](http://arxiv.org/abs/1502.04163)\]  
8. Adaptive spectral graph wavelets for collaborative filtering \[[11](http://arxiv.org/abs/2312.03167)\]  
9. Bridging Large Language Models and Graph Structure Learning Models for Robust Representation Learning \[[12](http://arxiv.org/abs/2410.12096)\]  
10. One-class Collaborative Filtering with Random Graphs: Annotated Version \[[13](http://arxiv.org/abs/1309.6786)\]  
11. Fair Augmentation for Graph Collaborative Filtering \[[14](http://arxiv.org/abs/2408.12208)\]  
12. Loss-aware Binarization of Deep Networks \[[15](http://arxiv.org/abs/1611.01600)\]  
13. PolyCF: Towards the Optimal Spectral Graph Filters for Collaborative Filtering \[[16](http://arxiv.org/abs/2401.12590)\]  
14. Improving Graph Collaborative Filtering with Neighborhood-enriched Contrastive Learning \[[17](http://arxiv.org/abs/2202.06200)\]  
15. GSPRec: On Improving Item Representations in Graph Signal Processing for Collaborative Filtering \[[18](http://arxiv.org/abs/2505.11552)\]  
16. AFDGCF: Adaptive Feature De-correlation Graph Collaborative Filtering for Recommendations \[[19](http://arxiv.org/abs/2403.17416)\]
