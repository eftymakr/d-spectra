## Related Works

Maximum Inner Product Search (MIPS) has been extensively studied in the context of high-dimensional data retrieval and machine learning. Traditional approaches to MIPS often rely solely on inner product (IP) similarity, which can lead to issues such as local optima and redundant computations \[[1' 2019-11-12](http://arxiv.org/abs/1911.04654v2)\]. Alternatively, some methods reduce the MIPS problem to nearest neighbor search under the Euclidean metric through space projection, but this often results in topology destruction and information loss \[[2' 2018-12-15](http://arxiv.org/abs/1812.06360v1)\]. Despite these divergent paradigms, recent work has argued that there is no inherent binary opposition between IP and Euclidean metrics \[[3' 2014-05-22](http://arxiv.org/abs/1405.5869v1)\]. Instead, by integrating both metrics into indexing and search algorithms, significant performance improvements can be achieved \[[4' 2023-09-16](http://arxiv.org/abs/2309.09013v1)\].

Several studies have explored approximate methods for MIPS, particularly in the context of large-scale datasets. For instance, Norm-Explicit Quantization (NEQ) improves existing vector quantization techniques by explicitly quantizing the norms of items, which is crucial for MIPS \[[5' 2014-06-19](http://arxiv.org/abs/1406.4966v2)\]. Similarly, Asymmetric LSH (ALSH) was introduced as the first provably sublinear time algorithm for approximate MIPS, leveraging asymmetric transformations to convert the problem into near neighbor search \[[6' 2023-01-25](http://arxiv.org/abs/2301.10622v1)\]. Norm-Ranging LSH further enhances this by partitioning datasets into sub-datasets to address long-tail distributions \[[7' 2019-08-23](http://arxiv.org/abs/1908.08656v2)\].

Another line of research focuses on the use of tree-based data structures for efficient MIPS. The paper by \[[8' 2021-10-14](http://arxiv.org/abs/2110.07131v1)\] presents a general branch-and-bound algorithm using a tree data structure, which significantly improves query time over naive search techniques. Similarly, the paper by \[[9' 2019-09-30](http://arxiv.org/abs/1909.13459v2)\] introduces a dual-tree algorithm for multiple queries, further enhancing efficiency. These tree-based approaches have been further refined with the introduction of the ip-NSW graph, which achieves an order of magnitude speedup over previous methods \[[10' 2018-09-24](http://arxiv.org/abs/1809.08782v2)\].

In addition to tree-based and hashing-based methods, there has been work on clustering-based approaches for MIPS. For example, the paper by \[[11' 2014-10-20](http://arxiv.org/abs/1410.5410v2)\] explores clustering-based nearest neighbor search, where points are partitioned into geometric shards to form an index, and only a few shards are searched during queries. This approach has been further refined with optimistic query routing, which incorporates the moments of the distribution of inner products within each shard to estimate the maximum inner product \[[12' 2015-09-04](http://arxiv.org/abs/1509.01469v1)\].

The problem of reverse MIPS, where the goal is to find users who would be interested in a given item, has also been addressed. The paper by \[[13' 2024-02-21](http://arxiv.org/abs/2402.13858v1)\] introduces Simpfer, a fast and exact algorithm for reverse MIPS that builds an index maintaining a lower bound of the maximum inner product, enabling efficient filtering of user vectors \[[14' 2012-02-28](http://arxiv.org/abs/1202.6101v1)\].

Finally, there has been research on diversity-aware $k$-MIPS, which aims to balance relevance and diversity in search results. The paper by \[[15' 2024-05-20](http://arxiv.org/abs/2405.12207v4)\] revisits and refines this problem by incorporating diversity objectives into the relevance objective, leading to more balanced and diverse search results \[[16' 2017-06-05](http://arxiv.org/abs/1706.01449v3)\].

### References

1. \[[1' 2019-11-12](http://arxiv.org/abs/1911.04654v2)\] Document 1  
2. \[[2' 2018-12-15](http://arxiv.org/abs/1812.06360v1)\] Document 2  
3. \[[3' 2014-05-22](http://arxiv.org/abs/1405.5869v1)\] Document 3  
4. \[[4' 2023-09-16](http://arxiv.org/abs/2309.09013v1)\] Document 4  
5. \[[5' 2014-06-19](http://arxiv.org/abs/1406.4966v2)\] Document 5  
6. \[[6' 2023-01-25](http://arxiv.org/abs/2301.10622v1)\] Document 6  
7. \[[7' 2019-08-23](http://arxiv.org/abs/1908.08656v2)\] Document 7  
8. \[[8' 2021-10-14](http://arxiv.org/abs/2110.07131v1)\] Document 8  
9. \[[9' 2019-09-30](http://arxiv.org/abs/1909.13459v2)\] Document 9  
10. \[[10' 2018-09-24](http://arxiv.org/abs/1809.08782v2)\] Document 10  
11. \[[11' 2014-10-20](http://arxiv.org/abs/1410.5410v2)\] Document 11  
12. \[[12' 2015-09-04](http://arxiv.org/abs/1509.01469v1)\] Document 12  
13. \[[13' 2024-02-21](http://arxiv.org/abs/2402.13858v1)\] Document 13  
14. \[[14' 2012-02-28](http://arxiv.org/abs/1202.6101v1)\] Document 14  
15. \[[15' 2024-05-20](http://arxiv.org/abs/2405.12207v4)\] Document 15  
16. \[[16' 2017-06-05](http://arxiv.org/abs/1706.01449v3)\] Document 16
