## Related Works

Maximum Inner Product Search (MIPS) has been extensively studied in recent years due to its critical role in recommendation systems, information retrieval, and high-dimensional data applications \[[1](http://arxiv.org/abs/1909.13459)\]. Traditional approaches to MIPS either rely solely on inner product similarity, which can suffer from local optima and redundant computations \[[1](http://arxiv.org/abs/1909.13459)\], or reduce the problem to Euclidean metric-based nearest neighbor search through space projection, which may lead to topology distortion and information loss \[[1](http://arxiv.org/abs/1909.13459)\]. However, recent works have demonstrated that these paradigms are not mutually exclusive and that integrating inner product and Euclidean metrics can lead to significant performance improvements \[[1](http://arxiv.org/abs/1909.13459)\].

The inner-product navigable small world graph (ip-NSW) has been proposed as a state-of-the-art method for approximate MIPS, achieving an order of magnitude speedup over existing baselines \[[2](http://arxiv.org/abs/1405.5869)\]. This method leverages a strong norm bias in the MIPS problem, where large norm items are more likely to be the result of MIPS \[[2](http://arxiv.org/abs/1405.5869)\]. The ip-NSW+ algorithm further improves performance by introducing an angular proximity graph, which enhances search efficiency by focusing on angular neighbors before conducting inner-product-based search \[[2](http://arxiv.org/abs/1405.5869)\].

Asymmetric LSH (ALSH) was introduced as the first provably sublinear time algorithm for approximate MIPS, enabling efficient hashing for inner product similarity \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. This approach extends the LSH framework to allow asymmetric transformations, converting inner products into approximate near neighbor search problems \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. The proposed method has been evaluated on real-world datasets such as Netflix and Movielens, demonstrating its effectiveness in collaborative filtering tasks \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\].

Norm-adjusted proximity graphs (NAPG) have also been proposed to improve MIPS performance by adjusting factors based on sampled data, leading to more meaningful connections in graph-based indexing \[[4](http://arxiv.org/abs/1610.03317)\]. This approach has been validated on a variety of datasets, showing strong empirical advantages over hash-based and quantization-based methods \[[4](http://arxiv.org/abs/1610.03317)\].

The greedy approach for budgeted MIPS, known as Greedy-MIPS, has been shown to outperform existing methods by allowing control over the trade-off between search efficiency and quality \[[5](https://www.semanticscholar.org/paper/f2171bc79fb72693f60c8e6b0dd547f7d4f850ac)\]. This method has been tested on large-scale datasets, achieving high precision with significant speedup \[[5](https://www.semanticscholar.org/paper/f2171bc79fb72693f60c8e6b0dd547f7d4f850ac)\].

In addition, the use of product quantization for nearest neighbor search has been explored, decomposing high-dimensional spaces into low-dimensional subspaces for efficient search \[[13](https://www.semanticscholar.org/paper/4748d22348e72e6e06c2476486afddbc76e5eca7)\]. This approach has been validated on large-scale datasets, demonstrating excellent search accuracy and scalability \[[13](https://www.semanticscholar.org/paper/4748d22348e72e6e06c2476486afddbc76e5eca7)\].

Recent works have also focused on improving the efficiency of exact MIPS, such as the blocked matrix multiply (BMM) approach and the MAX-IMUS algorithm, which leverage hardware efficiency and pruning techniques \[[9](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\]. These methods have been shown to outperform state-of-the-art solvers by up to an order of magnitude \[[9](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\].

The use of extreme order statistics for approximate MIPS has also been explored, leading to the development of the CEOs algorithm, which provides sublinear search time with recall guarantees \[[11](https://www.semanticscholar.org/paper/d204d3848bb76ecca93a0674230303785b82c3b2)\]. This method has been validated on large-scale datasets, achieving significant speedup over brute-force search \[[11](https://www.semanticscholar.org/paper/d204d3848bb76ecca93a0674230303785b82c3b2)\].

In summary, a variety of methods have been proposed to address the challenges of MIPS, ranging from graph-based approaches to hashing and quantization-based techniques. These methods have been evaluated on real-world datasets, demonstrating their effectiveness in improving search efficiency and accuracy.

References:
1. \[[1](http://arxiv.org/abs/1909.13459)\] [Context from Document 1]
2. \[[2](http://arxiv.org/abs/1405.5869)\] [Context from Document 1]
3. \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\] [Context from Document 2]
4. \[[4](http://arxiv.org/abs/1610.03317)\] [Context from Document 3]
5. \[[5](https://www.semanticscholar.org/paper/f2171bc79fb72693f60c8e6b0dd547f7d4f850ac)\] [Context from Document 4]
6. \[[6](http://arxiv.org/abs/2104.04406)\] [Context from Document 6]
7. \[[7](http://arxiv.org/abs/1202.6101)\] [Context from Document 7]
8. \[[8](http://arxiv.org/abs/1809.08782)\] [Context from Document 8]
9. \[[9](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\] [Context from Document 9]
10. \[[10](http://arxiv.org/abs/1410.5410)\] [Context from Document 10]
11. \[[11](https://www.semanticscholar.org/paper/d204d3848bb76ecca93a0674230303785b82c3b2)\] [Context from Document 11]
