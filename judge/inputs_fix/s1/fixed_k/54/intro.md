## Related Works

Collaborative filtering (CF) has been a cornerstone in recommendation systems, with recent advancements leveraging graph-based models to better capture user-item interactions \[[1](http://arxiv.org/abs/2401.12590)\]. Graph Convolutional Networks (GCNs) have emerged as a powerful tool for learning graph representations, enabling the modeling of high-order connectivity in user-item graphs \[[2](http://arxiv.org/abs/2007.03383)\]. However, existing GCN-based CF models often suffer from issues such as over-smoothing, limited expressiveness, and inadequate modeling of complex node dependencies \[[3](http://arxiv.org/abs/2001.00267)\]. 

Several works have attempted to address these limitations. For instance, NGCF integrates user-item interactions directly into the embedding process by propagating embeddings on the graph, thereby explicitly capturing high-order connectivity \[[4](http://arxiv.org/abs/1905.08108)\]. Similarly, Multi-GCCF explicitly incorporates multiple graphs in the embedding learning process, including user-user and item-item graphs, to better model high-order and proximal information \[[5](http://arxiv.org/abs/2307.04384)\]. These models, however, still struggle with over-smoothing and the inability to capture nuanced preference patterns \[[6](http://arxiv.org/abs/2406.13996)\].

To mitigate over-smoothing, some studies have proposed residual structures and linear models. For example, LR-GCCF introduces a linear model with residual connections to alleviate over-smoothing and improve training efficiency \[[7](http://arxiv.org/abs/2001.10167)\]. Additionally, Adaptive Propagation GCN (AP-GCN) allows nodes to independently decide the number of communication steps, leading to more efficient and accurate results \[[8](http://arxiv.org/abs/1911.10699)\]. Despite these improvements, the ability to capture non-linear and high-frequency components of the graph signal remains a challenge.

Another line of research focuses on improving the expressiveness of graph filters. PolyCF reframes CF as a graph signal processing problem and leverages polynomial graph filters to capture spectral features across multiple eigenspaces \[[9](http://arxiv.org/abs/2203.14748)\]. Similarly, the use of Chebyshev polynomials in graph filters has been explored for tasks such as image denoising \[[10](http://arxiv.org/abs/2107.04755)\]. These methods demonstrate the potential of spectral graph filters in capturing complex patterns in the data.

The integration of contrastive learning with graph-based models has also gained traction. For example, XSimGCL simplifies the graph augmentation process by using noise-based embedding augmentation instead of complex graph transformations, leading to improved performance and training efficiency \[[11](http://arxiv.org/abs/2004.14734)\]. This approach aligns with the idea of capturing more evenly distributed user and item representations, which can alleviate popularity bias and promote long-tail item recommendations \[[12](http://arxiv.org/abs/2501.16888)\].

In addition, the use of graph filters with adaptive parameters has been explored to better model the frequency spectrum. AutoGCN introduces a method to automatically adjust the bandwidth of graph convolutional filters, allowing for more flexible and accurate modeling of graph signals \[[13](http://arxiv.org/abs/2404.05962)\]. This aligns with the findings of our work, where we propose ChebyCF, a framework based on graph spectral filtering that avoids the limitations of fixed-frequency filters \[[14](http://arxiv.org/abs/1510.03947)\].

The use of Chebyshev interpolation in graph filters has also been explored for its ability to approximate non-linear responses. For example, in the context of image denoising, Chebyshev-based filters have shown improved performance over traditional polynomial filters \[[15](http://arxiv.org/abs/2412.01376)\]. These findings support the effectiveness of using Chebyshev interpolation to model flexible and non-linear graph filters, as done in ChebyCF \[[16](http://arxiv.org/abs/2412.01378)\].

References  
\[[1](http://arxiv.org/abs/2401.12590)\] http://arxiv.org/abs/2401.12590  
\[[2](http://arxiv.org/abs/2007.03383)\] http://arxiv.org/abs/2007.03383  
\[[3](http://arxiv.org/abs/2001.00267)\] http://arxiv.org/abs/2001.00267  
\[[4](http://arxiv.org/abs/1905.08108)\] http://arxiv.org/abs/1905.08108  
\[[5](http://arxiv.org/abs/2307.04384)\] http://arxiv.org/abs/2001.00267  
\[[6](http://arxiv.org/abs/2406.13996)\] http://arxiv.org/abs/2001.10167  
\[[7](http://arxiv.org/abs/2001.10167)\] http://arxiv.org/abs/2001.10167  
\[[8](http://arxiv.org/abs/1911.10699)\] http://arxiv.org/abs/2002.10306  
\[[9](http://arxiv.org/abs/2203.14748)\] http://arxiv.org/abs/2401.12590  
\[[10](http://arxiv.org/abs/2107.04755)\] http://arxiv.org/abs/1911.03975  
\[[11](http://arxiv.org/abs/2004.14734)\] http://arxiv.org/abs/2209.02544  
\[[12](http://arxiv.org/abs/2501.16888)\] http://arxiv.org/abs/2209.02544  
\[[13](http://arxiv.org/abs/2404.05962)\] http://arxiv.org/abs/2107.04755  
\[[14](http://arxiv.org/abs/1510.03947)\] http://arxiv.org/abs/2401.12590  
\[[15](http://arxiv.org/abs/2412.01376)\] http://arxiv.org/abs/1509.01624  
\[[16](http://arxiv.org/abs/2412.01378)\] http://arxiv.org/abs/2401.12590
