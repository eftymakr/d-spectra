## Related Works

Graph Convolutional Networks (GCNs) have become a cornerstone in collaborative filtering (CF) for recommendation systems, due to their ability to model complex interactions between users and items \[[1' 2020-07-07](http://arxiv.org/abs/2007.03383v2)\]. However, several limitations in existing GCN-based approaches have been identified. One major issue is the embedding layer, which often results in a latent space with limited capacity, thereby failing to capture locally observed but potentially valuable preference patterns \[[1' 2020-07-07](http://arxiv.org/abs/2007.03383v2)\]. This limitation is closely related to the design of graph filters, which typically involve a cut-off in the frequency spectrum and a restricted linear form \[[1' 2020-07-07](http://arxiv.org/abs/2007.03383v2)\]. 

To address these limitations, several works have explored alternative graph filtering techniques. For instance, RGCF \[[2' 2021-07-10](http://arxiv.org/abs/2107.04755v3)\] proposes a refined graph convolution approach that improves the expressiveness of user and item embeddings by carefully redesigning the aggregation process. Similarly, AutoGCN \[[3' 2024-01-23](http://arxiv.org/abs/2401.12590v2)\] introduces an automatic graph convolutional network that captures the full spectrum of graph signals and dynamically adjusts the bandwidth of filters. These approaches aim to enhance the modeling of high-order connectivities and reduce information loss during the aggregation process.

Another line of research focuses on the use of polynomial graph filters to process interaction signals. PolyCF \[[4' 2022-03-28](http://arxiv.org/abs/2203.14748v1)\] leverages polynomial graph filters to capture spectral features across multiple eigenspaces, enabling the model to approximate the optimal polynomial response function for recovering missing interactions. This approach is grounded in graph signal processing and is designed to improve the accuracy of collaborative filtering tasks.

In addition to spectral-based methods, some works have explored the use of IIR graph filters based on classical analog filter design methods, such as Butterworth, Chebyshev, and Elliptic functions \[[5' 2018-11-23](http://arxiv.org/abs/1811.10435v1)\]. These filters are designed to achieve more accurate frequency responses compared to autoregressive moving average (ARMA) and linear least-squares fitting (LLS) based methods. The design of these filters is particularly useful for applications requiring precise control over the frequency response.

The importance of filter size in graph convolutional networks has also been studied. For example, \[[6' 2024-12-02](http://arxiv.org/abs/2412.01378v1)\] introduces a hyper-parameter to control the filter size, influencing the receptive field over the graph. This allows for more flexible modeling of local and global patterns in the data. However, this approach does not directly address the issue of frequency spectrum cut-off in graph filters.

Furthermore, some works have focused on the integration of graph convolution with contrastive learning, such as in the case of SCCF \[[7' 2024-04-09](http://arxiv.org/abs/2404.05962v2)\], which combines graph convolution with a modified contrastive loss to improve the modeling of high-order connectivity. This approach highlights the potential of combining different learning paradigms to enhance the performance of collaborative filtering models.

In summary, the related works highlight the ongoing efforts to improve the modeling of user-item interactions through advanced graph filtering techniques. These approaches aim to overcome the limitations of traditional GCN-based models by introducing more flexible and expressive filtering mechanisms.

References:
1. \[[1' 2020-07-07](http://arxiv.org/abs/2007.03383v2)\] http://arxiv.org/abs/2007.03383v2
2. \[[2' 2021-07-10](http://arxiv.org/abs/2107.04755v3)\] http://arxiv.org/abs/2004.14734v1
3. \[[3' 2024-01-23](http://arxiv.org/abs/2401.12590v2)\] http://arxiv.org/abs/2107.04755v3
4. \[[4' 2022-03-28](http://arxiv.org/abs/2203.14748v1)\] http://arxiv.org/abs/2401.12590v2
5. \[[5' 2018-11-23](http://arxiv.org/abs/1811.10435v1)\] http://arxiv.org/abs/2203.14748v1
6. \[[6' 2024-12-02](http://arxiv.org/abs/2412.01378v1)\] http://arxiv.org/abs/1811.10435v1
7. \[[7' 2024-04-09](http://arxiv.org/abs/2404.05962v2)\] http://arxiv.org/abs/2406.13996v2
