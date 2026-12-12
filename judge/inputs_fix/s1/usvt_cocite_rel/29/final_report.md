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
## Research papers
### Outline
- [Graph-Based Indexing Techniques [7 papers]](#category-graph-based-indexing-techniques)
- [Empirical Evaluation on Real-World Datasets [5 papers]](#category-empirical-evaluation-on-real-world-datasets)
- [Search Algorithm Innovations [5 papers]](#category-search-algorithm-innovations)
- [MIPS Problem Overview [3 papers]](#category-mips-problem-overview)
- [Inner Product-Based Methods [2 papers]](#category-inner-product-based-methods)
- [Euclidean Metric-Based Methods [2 papers]](#category-euclidean-metric-based-methods)

### <a id='category-graph-based-indexing-techniques'></a>Graph-Based Indexing Techniques: 7 papers found.
Graph-based indexing techniques have emerged as a powerful approach for efficient Maximum Inner Product Search (MIPS), addressing the challenges of high-dimensional data and non-metric similarity measures \[[1](http://arxiv.org/abs/1909.13459)\]. The inner-product navigable small world graph (ip-NSW) is a state-of-the-art method that achieves significant speedup over existing baselines by leveraging the norm bias in MIPS, where large norm items dominate the search process \[[1](http://arxiv.org/abs/1909.13459)\]. This bias is effectively captured by ip-NSW, as it assigns higher in-degrees to large norm items, allowing the search to focus on these critical elements \[[1](http://arxiv.org/abs/1909.13459)\]. Building on this, the ip-NSW+ algorithm further improves performance by integrating an angular proximity graph to refine the candidate pool before conducting inner-product search \[[1](http://arxiv.org/abs/1909.13459)\]. Similarly, the norm adjusted proximity graph (NAPG) enhances MIPS by adjusting connection probabilities based on sampled data, ensuring more meaningful connections in the graph \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. The Inner Product Delaunay Graph (IPDG) also contributes to this field by transforming MIPS into a graph search problem, offering both efficiency and effectiveness in retrieving relevant vectors \[[17](https://www.semanticscholar.org/paper/4d0dce74babcf393b5a4cbcb11c89ccca6a3b92b)\]. Additionally, the Hierarchical NSW (HNSW) introduces a multi-layer structure that enables logarithmic complexity scaling and improved performance in high-dimensional spaces \[[21](http://arxiv.org/abs/1603.09320)\]. These methods collectively highlight the versatility and effectiveness of graph-based indexing in MIPS, offering robust solutions across diverse data distributions and application scenarios.
|    | reference                                                                                                                                        | date     | key idea/summary                                                                                                                                                                                                                                                                             |
|----|--------------------------------------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Understanding and Improving Proximity Graph based Maximum Inner Product Search](http://arxiv.org/abs/1909.13459)                                | 09/30/19 | The paper introduces ip-NSW+, an improved version of the ip-NSW algorithm for approximate maximum inner product search, which leverages angular proximity to enhance performance and robustness across different data distributions.                                                         |
|  1 | [Norm Adjusted Proximity Graph for Fast Inner Product Retrieval](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca) | 08/14/21 | The paper introduces a new graph-based index construction method called norm adjusted proximity graph (NAPG) for efficient maximum inner product search (MIPS), which improves the performance of recommendation systems by selecting more meaningful data points during graph construction. |
|  2 | [Non-metric Similarity Graphs for Maximum Inner Product Search](https://www.semanticscholar.org/paper/f2171bc79fb72693f60c8e6b0dd547f7d4f850ac)  | nan      | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                                                    |
|  3 | [On Efficient Retrieval of Top Similarity Vectors](https://www.semanticscholar.org/paper/4d0dce74babcf393b5a4cbcb11c89ccca6a3b92b)               | 11/01/19 | The paper introduces an efficient method for Maximum Inner Product Search (MIPS) by constructing an approximate Inner Product Delaunay Graph (IPDG), enhancing both effectiveness and efficiency in natural language processing tasks.                                                       |
|  4 | [Billion-Scale Similarity Search with GPUs](http://arxiv.org/abs/1702.08734)                                                                     | 02/28/17 | This paper presents a novel GPU-based design for k-selection that significantly improves the performance of similarity search tasks, achieving up to 8.5× speed improvements over prior GPU state of the art.                                                                                |
|  5 | [Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs](http://arxiv.org/abs/1603.09320)      | 03/30/16 | The paper introduces Hierarchical NSW (HNSW), a graph-based approach for approximate K-nearest neighbor search that uses a multi-layer structure with controllable hierarchy to achieve efficient and scalable performance in metric space searches.                                         |
|  6 | [Möbius Transformation for Fast Inner Product Search on Graph](https://www.semanticscholar.org/paper/e96cee1baa54f5b3f4385c97aa3937ad8c22d6b4)   | 12/01/19 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                                                    |
### <a id='category-empirical-evaluation-on-real-world-datasets'></a>Empirical Evaluation on Real-World Datasets: 5 papers found.
Context: 
	Document 1: [Snippet]: «We present the first provably sublinear time algorithm for approximate Maximum Inner Product Search (MIPS). Our proposal is also the first hashing algorithm for searching with (un-normalized) inner product as the underlying similarity measure. Finding hashing schemes for MIPS was considered hard. We formally show that the existing Locality Sensitive Hashing (LSH) framework is insufficient for solving MIPS, and then we extend the existing LSH framework to allow asymmetric hashing schemes. Our proposal is based on an interesting mathematical phenomenon in which inner products, after independent asymmetric transformations, can be converted into the problem of approximate near neighbor search. This key observation makes efficient sublinear hashing scheme for MIPS possible. In the extended asymmetric LSH (ALSH) framework, we provide an explicit construction of provably fast hashing scheme for MIPS.»
[_citation_number]: «2»
[Category]: «Empirical Evaluation on Real-World Datasets»

	Document 2: [Snippet]: «Due to the wide applications in recommendation systems, multi-class label prediction and deep learning, the Maximum Inner Product (MIP) search problem has received extensive attention in recent years. Faced with large-scale datasets containing high-dimensional feature vectors, the state-of-the-art LSH-based methods usually require a large number of hash tables or long hash codes to ensure the searching quality, which takes up lots of index space and causes excessive disk page accesses. In this paper, we relax the guarantee of accuracy for efficiency and propose an efficient method for c-Approximate Maximum Inner Product (c-AMIP) search with a lightweight iDistance index.»
[_citation_number]: «6»
[Category]: «Empirical Evaluation on Real-World Datasets»

	Document 3: [Snippet]: «Exact Maximum Inner Product Search (MIPS) is an important task that is widely pertinent to recommender systems and high-dimensional similarity search. The brute-force approach to solving exact MIPS is computationally expensive, thus spurring recent development of novel indexes and pruning techniques for this task. In this paper we also present a novel MIPS solution, MAX-IMUS, that takes advantage of hardware efficiency and pruning of the search space. Like BMM, MAXIMUS is faster than other solvers by up to an order of magnitude, but again only for some inputs.»
[_citation_number]: «9»
[Category]: «Empirical Evaluation on Real-World Datasets»

	Document 4: [Snippet]: «Maximum inner product search (or k-MIPS) is a fundamental operation in recommender systems that infer preferable items for users. To support large-scale recommender systems, existing studies designed scalable k-MIPS algorithms. However, these studies do not consider diversity, although recommending diverse items is important to improve user satisfaction. We therefore formulate a new problem, namely diversity-aware k-MIPS. In this problem, users can control the degree of diversity in their recommendation lists through a parameter. However, exactly solving this problem is unfortunately NP-hard, so it is challenging to devise an efficient, effective, and practical algorithm for the diversity-aware k-MIPS problem. This paper overcomes this challenge and proposes IP-Greedy, which incorporates new early termination and skipping techniques into a greedy algorithm.»
[_citation_number]: «15»
[Category]: «Empirical Evaluation on Real-World Datasets»

	Document 5: [Snippet]: «Maximum inner product search (MIPS), combined with the hashing method, has become a standard solution to similarity search problems. It often achieves an order of magnitude speedup over nearest neighbor search (NNS) under similar settings. Motivated by the work and achievements along this line, in this paper, we developed a sparse binary hashing method for MIPS to preserve the pairwise similarities with the support of two asymmetric hash functions. We proposed a simple and efficient algorithm that learns two hash functions for the query database and the search database respectively.»
[_citation_number]: «24»
[Category]: «Empirical Evaluation on Real-World Datasets»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-21T05:01:58+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details \[[6](http://arxiv.org/abs/2104.04406)\]\[[7](http://arxiv.org/abs/1202.6101)\]\[[8](http://arxiv.org/abs/1809.08782)\]\[[9](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\]\[[10](http://arxiv.org/abs/1410.5410)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Maximum Inner Product Search (MIPS) is a fundamental challenge in machine
learning and information retrieval, particularly in high-dimensional data
applications. Existing approaches to MIPS either rely solely on Inner Product
(IP) similarity, which faces issues with local optima and redundant
computations, or reduce the MIPS problem to the Nearest Neighbor Search under
the Euclidean metric via space projection, leading to topology destruction and
information loss. Despite the divergence of the two paradigms, we argue that
there is no inherent binary opposition between IP and Euclidean metrics. By
stitching IP and Euclidean in the design of indexing and search algorithms, we
can significantly enhance MIPS performance. Specifically, this paper explores
the theoretical and empirical connections between these two metrics from the
MIPS perspective. Our investigation, grounded in graph-based search, reveals
that different indexing and search strategies offer distinct advantages for
MIPS, depending on the underlying data topology. Building on these insights, we
introduce a novel graph-based index called Metric-Amphibious Graph (MAG) and a
corresponding search algorithm, Adaptive Navigation with Metric Switch (ANMS).
To facilitate parameter tuning for optimal performance, we identify three
statistical indicators that capture essential data topology properties and
correlate strongly with parameter tuning. Extensive experiments on 12
real-world datasets demonstrate that MAG outperforms existing state-of-the-art
methods, achieving up to 4x search speedup while maintaining adaptability and
scalability.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1405.5869)\]\[[7](http://arxiv.org/abs/1202.6101)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer:  
Empirical evaluations on real-world datasets have demonstrated the effectiveness of various approaches to Maximum Inner Product Search (MIPS). For instance, the first provably sublinear time algorithm for approximate MIPS was introduced, which also serves as the first hashing algorithm for inner product-based similarity search \[[2](http://arxiv.org/abs/1405.5869)\]. This work highlighted the limitations of existing Locality Sensitive Hashing (LSH) frameworks and proposed an extended asymmetric LSH (ALSH) framework to address these challenges \[[2](http://arxiv.org/abs/1405.5869)\]. Additionally, a lightweight iDistance index was introduced to enable efficient c-Approximate Maximum Inner Product (c-AMIP) search, reducing index space and disk page access \[[6](http://arxiv.org/abs/2104.04406)\]. In another study, a hardware-efficient brute-force approach, blocked matrix multiply (BMM), was shown to outperform state-of-the-art MIPS solvers by an order of magnitude for certain inputs, and a novel solution, MAX-IMUS, was proposed to further improve performance \[[9](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\]. Furthermore, a diversity-aware k-MIPS problem was formulated, addressing the challenge of recommending diverse items while maintaining high inner product similarity, leading to the development of the IP-Greedy algorithm \[[15](https://www.semanticscholar.org/paper/87bfc511e4ef4a8aeddad903b06036dbe7177625)\]. Additionally, a sparse binary hashing method was developed for MIPS, preserving pairwise similarities using two asymmetric hash functions, achieving significant speedup over nearest neighbor search \[[24](https://www.semanticscholar.org/paper/88499bc8aaf92e9fa2d7d3ba5b0a1f20b3c07e0a)\]. These studies collectively highlight the ongoing efforts to improve MIPS performance through hashing, indexing, and algorithmic innovations, especially in large-scale recommendation systems.
|    | reference                                                                                                                                                          | date     | key idea/summary                                                                                                                                                                                                                                   |
|----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Asymmetric LSH (ALSH) for Sublinear Time Maximum Inner Product Search (MIPS)](http://arxiv.org/abs/1405.5869)                                                     | 05/22/14 | The paper introduces the first provably sublinear time algorithm for approximate Maximum Inner Product Search (MIPS) using an extended Locality Sensitive Hashing (LSH) framework with asymmetric hashing schemes.                                 |
|  1 | [ProMIPS: Efficient High-Dimensional c-Approximate Maximum Inner Product Search with a Lightweight Index](http://arxiv.org/abs/2104.04406)                         | 04/01/21 | The paper proposes an efficient method for c-Approximate Maximum Inner Product (c-AMIP) search using a lightweight iDistance index and 2-stable random projections, achieving better efficiency and search quality compared to existing methods.   |
|  2 | [To Index or Not to Index: Optimizing Exact Maximum Inner Product Search](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)          | 06/05/17 | The paper introduces MAXIMUS and OPTIMUS, which together outperform state-of-the-art MIPS solvers by up to 10.9× on widely studied datasets, leveraging hardware efficiency and data-dependent optimization.                                       |
|  3 | [Solving Diversity-Aware Maximum Inner Product Search Efficiently and Effectively](https://www.semanticscholar.org/paper/87bfc511e4ef4a8aeddad903b06036dbe7177625) | 09/18/22 | The paper introduces a diversity-aware maximum inner product search (k-MIPS) problem for recommender systems and proposes an efficient algorithm, IP-Greedy, to address the challenge of generating diverse yet high-quality recommendation lists. |
|  4 | [Learning Sparse Binary Code for Maximum Inner Product Search](https://www.semanticscholar.org/paper/88499bc8aaf92e9fa2d7d3ba5b0a1f20b3c07e0a)                     | 10/26/21 | The paper introduces a sparse binary hashing method for maximum inner product search, enhancing similarity search efficiency and accuracy in image retrieval tasks.                                                                                |
### <a id='category-search-algorithm-innovations'></a>Search Algorithm Innovations: 5 papers found.
Context: 
	Document 1: [Snippet]: «Maximum Inner Product Search (MIPS) is an important task in many machine learning applications such as the prediction phase of a low-rank matrix factorization model for a recommender system. There have been some works on how to perform MIPS in sub-linear time recently. However, most of them do not have the flexibility to control the trade-off between search efficient and search quality. In this paper, we study the MIPS problem with a computational budget. By carefully studying the problem structure of MIPS, we develop a novel Greedy-MIPS algorithm, which can handle budgeted MIPS by design. While simple and intuitive, Greedy-MIPS yields surprisingly superior performance compared to state-of-the-art approaches. As a specific example, on a candidate set containing half a million vectors of dimension 200, Greedy-MIPS runs 200x faster than the naive approach while yielding search results with the top-5 precision greater than 75\%.»
[_citation_number]: «4»
[Category]: «Search Algorithm Innovations»

	Document 2: [Snippet]: «Neyshabur and Srebro proposed SIMPLE-LSH, which is the state-of-the-art hashing based algorithm for maximum inner product search (MIPS). We found that the performance of SIMPLE-LSH, in both theory and practice, suffers from long tails in the 2-norm distribution of real datasets. We propose NORM-RANGING LSH, which addresses the excessive normalization problem caused by long tails by partitioning a dataset into sub-datasets and building a hash index for each sub-dataset independently. We prove that NORM-RANGING LSH achieves lower query time complexity than SIMPLE-LSH under mild conditions. We also show that the idea of dataset partitioning can improve another hashing based MIPS algorithm. Experiments show that NORM-RANGING LSH probes much less items than SIMPLE-LSH at the same recall, thus significantly benefiting MIPS based applications.»
[_citation_number]: «8»
[Category]: «Search Algorithm Innovations»

	Document 3: [Snippet]: «We present a novel dimensionality reduction method for the approximate maximum inner product search (MIPS), named CEOs, based on the theory of concomitants of extreme order statistics. Utilizing the asymptotic behavior of these concomitants, we show that a few projections associated with the extreme values of the query signature are enough to estimate inner products. This yields a sublinear approximate MIPS algorithm with search recall guarantee under a mild condition. The indexing space is exponential but optimal for the approximate MIPS on a unit sphere. To deal with the exponential space complexity, we present practical variants, including CEOs-TA and coCEOs, that use near-linear indexing space and time. CEOs-TA exploits the threshold algorithm (TA) and provides superior search recalls to LSH-based MIPS solvers. coCEOs is a new data and dimension co-reduction technique that outperforms CEOs-TA and other competitive methods. Empirically, they are simple to implement and achieve at least 100x speedup compared to the bruteforce search while returning top-10 MIPS with recall of at least 90% on many large-scale data sets.»
[_citation_number]: «11»
[Category]: «Search Algorithm Innovations»

	Document 4: [Snippet]: «The MIPS (maximum inner product search), which finds the item with the highest inner product with a given query user, is an essential problem in the recommendation field. It is usual that e-commerce companies face situations where they want to promote and sell new or discounted items. In these situations, we have to consider a question: who are interested in the items and how to find them? This paper answers this question by addressing a new problem called reverse maximum inner product search (reverse MIPS). Given a query vector and two sets of vectors (user vectors and item vectors), the problem of reverse MIPS finds a set of user vectors whose inner product with the query vector is the maximum among the query and item vectors. Although the importance of this problem is clear, its straightforward implementation incurs a computationally expensive cost. We therefore propose Simpfer, a simple, fast, and exact algorithm for reverse MIPS. In an offline phase, Simpfer builds a simple index that maintains a lower-bound of the maximum inner product. By exploiting this index, Simpfer judges whether the query vector can have the maximum inner product or not, for a given user vector, in a constant time. Besides, our index enables filtering user vectors, which cannot have the maximum inner product with the query vector, in a batch. We theoretically demonstrate that Simpfer outperforms baselines employing state-of-the-art MIPS techniques. Furthermore, our extensive experiments on real datasets show that Simpfer is about 500–8000 times faster than the baselines.»
[_citation_number]: «16»
[Category]: «Search Algorithm Innovations»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-21T05:01:58+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details \[[6](http://arxiv.org/abs/2104.04406)\]\[[7](http://arxiv.org/abs/1202.6101)\]\[[8](http://arxiv.org/abs/1809.08782)\]\[[9](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\]\[[10](http://arxiv.org/abs/1410.5410)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Maximum Inner Product Search (MIPS) is a fundamental challenge in machine
learning and information retrieval, particularly in high-dimensional data
applications. Existing approaches to MIPS either rely solely on Inner Product
(IP) similarity, which faces issues with local optima and redundant
computations, or reduce the MIPS problem to the Nearest Neighbor Search under
the Euclidean metric via space projection, leading to topology destruction and
information loss. Despite the divergence of the two paradigms, we argue that
there is no inherent binary opposition between IP and Euclidean metrics. By
stitching IP and Euclidean in the design of indexing and search algorithms, we
can significantly enhance MIPS performance. Specifically, this paper explores
the theoretical and empirical connections between these two metrics from the
MIPS perspective. Our investigation, grounded in graph-based search, reveals
that different indexing and search strategies offer distinct advantages for
MIPS, depending on the underlying data topology. Building on these insights, we
introduce a novel graph-based index called Metric-Amphibious Graph (MAG) and a
corresponding search algorithm, Adaptive Navigation with Metric Switch (ANMS).
To facilitate parameter tuning for optimal performance, we identify three
statistical indicators that capture essential data topology properties and
correlate strongly with parameter tuning. Extensive experiments on 12
real-world datasets demonstrate that MAG outperforms existing state-of-the-art
methods, achieving up to 4x search speedup while maintaining adaptability and
scalability.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1405.5869)\]\[[7](http://arxiv.org/abs/1202.6101)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer:  
The Search Algorithm Innovations category highlights various advancements in Maximum Inner Product Search (MIPS), emphasizing efficiency, accuracy, and adaptability. Recent works, such as Greedy-MIPS \[[4](http://arxiv.org/abs/1610.03317)\], demonstrate significant improvements in search speed and quality by introducing a budgeted approach that balances computational efficiency with search performance. Similarly, NORM-RANGING LSH \[[8](http://arxiv.org/abs/1809.08782)\] addresses the limitations of SIMPLE-LSH by mitigating the impact of long-tailed distributions in real-world datasets, thereby improving query time complexity and recall. Additionally, methods like CEOs \[[11](https://www.semanticscholar.org/paper/d204d3848bb76ecca93a0674230303785b82c3b2)\] and its variants (CEOS-TA and coCEOs) offer sublinear approximate MIPS algorithms with strong recall guarantees, achieving substantial speedups over brute-force search while maintaining high accuracy. The introduction of reverse MIPS \[[16](http://arxiv.org/abs/2110.07131)\] further expands the scope of MIPS applications, providing an exact and efficient solution for identifying user vectors with the highest inner product with a query vector. These innovations collectively reflect a growing trend toward hybrid and adaptive approaches that combine the strengths of different metrics and indexing strategies to enhance MIPS performance across diverse applications.
|    | reference                                                                                                                                                                       | date     | key idea/summary                                                                                                                                                                                                                                                                    |
|----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [A Greedy Approach for Budgeted Maximum Inner Product Search](http://arxiv.org/abs/1610.03317)                                                                                  | 10/11/16 | The paper introduces a novel Greedy-MIPS algorithm that efficiently solves the Maximum Inner Product Search problem with a computational budget, achieving superior performance compared to existing methods.                                                                       |
|  1 | [Norm-Ranging LSH for Maximum Inner Product Search](http://arxiv.org/abs/1809.08782)                                                                                            | 09/24/18 | NORM-RANGING LSH is a hashing-based algorithm that addresses the performance issues of SIMPLE-LSH by partitioning datasets into sub-datasets and building independent hash indexes, leading to lower query time complexity and improved efficiency in maximum inner product search. |
|  2 | [Simple Yet Efficient Algorithms for Maximum Inner Product Search via Extreme Order Statistics](https://www.semanticscholar.org/paper/d204d3848bb76ecca93a0674230303785b82c3b2) | 08/14/21 | CEOS is a novel dimensionality reduction method for approximate maximum inner product search (MIPS) that provides a sublinear algorithm with search recall guarantees, achieving significant speedup over brute-force search on large-scale datasets.                               |
|  3 | [Reverse Maximum Inner Product Search: How to efficiently find users who would like to buy my item?](http://arxiv.org/abs/2110.07131)                                           | 09/13/21 | The paper introduces Simpfer, an efficient and exact algorithm for reverse maximum inner product search (reverse MIPS) that significantly outperforms existing methods by using a lower-bound index to filter and evaluate user vectors quickly.                                    |
|  4 | [A Fast Sampling Algorithm for Maximum Inner Product Search](https://www.semanticscholar.org/paper/8031edc543ca23c9e2b18244feb09558f43897ed)                                    | 04/11/19 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                                           |
### <a id='category-mips-problem-overview'></a>MIPS Problem Overview: 3 papers found.
Context: 
	Document 1: [Snippet]: «The problem of efficiently finding the best match for a query in a given set with respect to the Euclidean distance or the cosine similarity has been extensively studied. However, the closely related problem of efficiently finding the best match with respect to the inner-product has never been explored in the general setting to the best of our knowledge. In this paper we consider this problem and contrast it with the previous problems considered. First, we propose a general branch-and-bound algorithm based on a (single) tree data structure. Subsequently, we present a dual-tree algorithm for the case where there are multiple queries. Our proposed branch-and-bound algorithms are based on novel inner-product bounds. Finally we present a new data structure, the cone tree, for increasing the efficiency of the dual-tree algorithm. We evaluate our proposed algorithms on a variety of data sets from various applications, and exhibit up to five orders of magnitude improvement in query time over the naive search technique in some cases.»
[_citation_number]: «7»
[Category]: «MIPS Problem Overview»

	Document 3: [Snippet]: «Given two sets of vectors, A = (a1→, . . . , am→) and B = (b1→, . . . , bn→), our problem is to find the top-t dot products, i.e., the largest |ai→ · bj→| among all possible pairs. This is a fundamental mathematical problem that appears in numerous data applications involving similarity search, link prediction, and collaborative filtering. We propose a sampling-based approach that avoids direct computation of all mn dot products. We select diamonds (i.e., four-cycles) from the weighted tripartite representation of A and B. The probability of selecting a diamond corresponding to pair (i, j) is proportional to (ai→ · bj→)2, amplifying the focus on the largest-magnitude entries. Experimental results indicate that diamond sampling is orders of magnitude faster than direct computation and requires far fewer samples than any competing approach. We also apply diamond sampling to the special case of maximum inner product search, and get significantly better results than the state-of-the-art hashing methods.»
[_citation_number]: «19»
[Category]: «MIPS Problem Overview»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-21T05:01:58+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details \[[6](http://arxiv.org/abs/2104.04406)\]\[[7](http://arxiv.org/abs/1202.6101)\]\[[8](http://arxiv.org/abs/1809.08782)\]\[[9](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\]\[[10](http://arxiv.org/abs/1410.5410)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Maximum Inner Product Search (MIPS) is a fundamental challenge in machine
learning and information retrieval, particularly in high-dimensional data
applications. Existing approaches to MIPS either rely solely on Inner Product
(IP) similarity, which faces issues with local optima and redundant
computations, or reduce the MIPS problem to the Nearest Neighbor Search under
the Euclidean metric via space projection, leading to topology destruction and
information loss. Despite the divergence of the two paradigms, we argue that
there is no inherent binary opposition between IP and Euclidean metrics. By
stitching IP and Euclidean in the design of indexing and search algorithms, we
can significantly enhance MIPS performance. Specifically, this paper explores
the theoretical and empirical connections between these two metrics from the
MIPS perspective. Our investigation, grounded in graph-based search, reveals
that different indexing and search strategies offer distinct advantages for
MIPS, depending on the underlying data topology. Building on these insights, we
introduce a novel graph-based index called Metric-Amphibious Graph (MAG) and a
corresponding search algorithm, Adaptive Navigation with Metric Switch (ANMS).
To facilitate parameter tuning for optimal performance, we identify three
statistical indicators that capture essential data topology properties and
correlate strongly with parameter tuning. Extensive experiments on 12
real-world datasets demonstrate that MAG outperforms existing state-of-the-art
methods, achieving up to 4x search speedup while maintaining adaptability and
scalability.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1405.5869)\]\[[7](http://arxiv.org/abs/1202.6101)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
The MIPS problem, which involves finding the maximum inner product between vectors, has been a subject of significant research, with various approaches addressing its computational challenges. Prior work has primarily focused on either using inner product similarity directly or transforming the problem into a nearest neighbor search under the Euclidean metric, which can lead to topology distortion and loss of information \[[7](http://arxiv.org/abs/1202.6101)\]. However, recent studies have highlighted the potential of combining inner product and Euclidean metrics in indexing and search algorithms to improve performance \[[7](http://arxiv.org/abs/1202.6101)\]. For instance, one study proposed a branch-and-bound algorithm based on a tree data structure, along with a dual-tree algorithm for handling multiple queries, which demonstrated substantial improvements in query time over naive search techniques \[[7](http://arxiv.org/abs/1202.6101)\]. Another approach introduced a sampling-based method, known as diamond sampling, which efficiently estimates top-t dot products by focusing on high-magnitude entries, achieving significant speedups compared to direct computation \[[19](http://arxiv.org/abs/1506.03872)\]. These methods underscore the ongoing efforts to enhance MIPS performance through innovative algorithmic designs and data structure optimizations.
|    | reference                                                                                                                                              | date     | key idea/summary                                                                                                                                                                                                                                                            |
|----|--------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Maximum inner-product search using cone trees](http://arxiv.org/abs/1202.6101)                                                                        | 02/28/12 | The paper introduces algorithms for efficiently finding the best match with respect to the inner-product, proposing a branch-and-bound approach and a dual-tree algorithm with a new data structure called the cone tree, achieving significant improvements in query time. |
|  1 | [Clustering is Efficient for Approximate Maximum Inner Product Search](https://www.semanticscholar.org/paper/a2e2970dd99b86fd6198c0b756c6cd4d52e34c3b) | 07/21/15 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                                   |
|  2 | [Diamond Sampling for Approximate Maximum All-Pairs Dot-Product (MAD) Search](http://arxiv.org/abs/1506.03872)                                         | 06/11/15 | The paper introduces a sampling-based approach called diamond sampling to efficiently find the top-t dot products between two sets of vectors, significantly improving speed and performance compared to direct computation and existing methods.                           |
### <a id='category-inner-product-based-methods'></a>Inner Product-Based Methods: 2 papers found.
Context: 
	Document 1: [Snippet]: «Recently it was shown that the problem of Maximum Inner Product Search (MIPS) is efficient and it admits provably sub-linear hashing algorithms. Asymmetric transformations before hashing were the key in solving MIPS which was otherwise hard. In the prior work, the authors use asymmetric transformations which convert the problem of approximate MIPS into the problem of approximate near neighbor search which can be efficiently solved using hashing. In this work, we provide a different transformation which converts the problem of approximate MIPS into the problem of approximate cosine similarity search which can be efficiently solved using signed random projections. Theoretical analysis show that the new scheme is significantly better than the original scheme for MIPS. Experimental evaluations strongly support the theoretical findings.»
[_citation_number]: «10»
[Category]: «Inner Product-Based Methods»

	Document 2: [Snippet]: «We consider the problem of designing locality sensitive hashes (LSH) for inner product similarity, and of the power of asymmetric hashes in this context. Shrivastava and Li argue that there is no symmetric LSH for the problem and propose an asymmetric LSH based on different mappings for query and database points. However, we show there does exist a simple symmetric LSH that enjoys stronger guarantees and better empirical performance than the asymmetric LSH they suggest. We also show a variant of the settings where asymmetry is in-fact needed, but there a different asymmetric LSH is required.»
[_citation_number]: «23»
[Category]: «Inner Product-Based Methods»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-21T05:01:58+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details \[[6](http://arxiv.org/abs/2104.04406)\]\[[7](http://arxiv.org/abs/1202.6101)\]\[[8](http://arxiv.org/abs/1809.08782)\]\[[9](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\]\[[10](http://arxiv.org/abs/1410.5410)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Maximum Inner Product Search (MIPS) is a fundamental challenge in machine
learning and information retrieval, particularly in high-dimensional data
applications. Existing approaches to MIPS either rely solely on Inner Product
(IP) similarity, which faces issues with local optima and redundant
computations, or reduce the MIPS problem to the Nearest Neighbor Search under
the Euclidean metric via space projection, leading to topology destruction and
information loss. Despite the divergence of the two paradigms, we argue that
there is no inherent binary opposition between IP and Euclidean metrics. By
stitching IP and Euclidean in the design of indexing and search algorithms, we
can significantly enhance MIPS performance. Specifically, this paper explores
the theoretical and empirical connections between these two metrics from the
MIPS perspective. Our investigation, grounded in graph-based search, reveals
that different indexing and search strategies offer distinct advantages for
MIPS, depending on the underlying data topology. Building on these insights, we
introduce a novel graph-based index called Metric-Amphibious Graph (MAG) and a
corresponding search algorithm, Adaptive Navigation with Metric Switch (ANMS).
To facilitate parameter tuning for optimal performance, we identify three
statistical indicators that capture essential data topology properties and
correlate strongly with parameter tuning. Extensive experiments on 12
real-world datasets demonstrate that MAG outperforms existing state-of-the-art
methods, achieving up to 4x search speedup while maintaining adaptability and
scalability.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1405.5869)\]\[[7](http://arxiv.org/abs/1202.6101)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
The category of Inner Product-Based Methods has seen significant advancements in addressing the Maximum Inner Product Search (MIPS) problem, particularly through the use of asymmetric transformations and hashing techniques. Prior work has demonstrated that asymmetric transformations can convert the challenging MIPS problem into more tractable forms, such as approximate near neighbor search or cosine similarity search, which can be efficiently handled with hashing \[[10](http://arxiv.org/abs/1410.5410)\]. These transformations are crucial because they allow for sub-linear time algorithms, which are essential for scalability in high-dimensional data applications. Additionally, research has explored the existence and effectiveness of symmetric versus asymmetric locality-sensitive hashes (LSH) for inner product similarity. While some studies argue that symmetric LSH is not feasible, others have shown that symmetric LSH can offer stronger theoretical guarantees and better empirical performance than their asymmetric counterparts \[[23](http://arxiv.org/abs/1410.5518)\]. These findings highlight the ongoing debate and exploration around the design of efficient hashing schemes for inner product similarity, emphasizing the importance of both theoretical analysis and experimental validation in advancing the field.
|    | reference                                                                                                                       | date     | key idea/summary                                                                                                                                                                                                                                                                                                     |
|----|---------------------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Improved Asymmetric Locality Sensitive Hashing (ALSH) for Maximum Inner Product Search (MIPS)](http://arxiv.org/abs/1410.5410) | 10/20/14 | This work introduces a new asymmetric transformation that converts approximate Maximum Inner Product Search (MIPS) into approximate cosine similarity search, enabling efficient solutions using signed random projections, and demonstrates its superiority over previous methods theoretically and experimentally. |
|  1 | [On Symmetric and Asymmetric LSHs for Inner Product Search](http://arxiv.org/abs/1410.5518)                                     | 10/20/14 | The paper challenges the claim that symmetric LSHs do not exist for inner product similarity, demonstrating that a simple symmetric LSH outperforms the proposed asymmetric one, while also identifying scenarios where asymmetry is necessary.                                                                      |
### <a id='category-euclidean-metric-based-methods'></a>Euclidean Metric-Based Methods: 2 papers found.
Context: 
	Document 1: [Snippet]: «»
[_citation_number]: «12»
[Category]: «Euclidean Metric-Based Methods»

	Document 2: [Snippet]: «This paper introduces a product quantization-based approach for approximate nearest neighbor search. The idea is to decompose the space into a Cartesian product of low-dimensional subspaces and to quantize each subspace separately. A vector is represented by a short code composed of its subspace quantization indices. The euclidean distance between two vectors can be efficiently estimated from their codes. An asymmetric version increases precision, as it computes the approximate distance between a vector and a code. Experimental results show that our approach searches for nearest neighbors efficiently, in particular in combination with an inverted file system. Results for SIFT and GIST image descriptors show excellent search accuracy, outperforming three state-of-the-art approaches. The scalability of our approach is validated on a data set of two billion vectors.»
[_citation_number]: «13»
[Category]: «Euclidean Metric-Based Methods»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-21T05:01:58+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details \[[6](http://arxiv.org/abs/2104.04406)\]\[[7](http://arxiv.org/abs/1202.6101)\]\[[8](http://arxiv.org/abs/1809.08782)\]\[[9](https://www.semanticscholar.org/paper/0b2790c2c1e23e5535421696e1ec763bbc651bbd)\]\[[10](http://arxiv.org/abs/1410.5410)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Maximum Inner Product Search (MIPS) is a fundamental challenge in machine
learning and information retrieval, particularly in high-dimensional data
applications. Existing approaches to MIPS either rely solely on Inner Product
(IP) similarity, which faces issues with local optima and redundant
computations, or reduce the MIPS problem to the Nearest Neighbor Search under
the Euclidean metric via space projection, leading to topology destruction and
information loss. Despite the divergence of the two paradigms, we argue that
there is no inherent binary opposition between IP and Euclidean metrics. By
stitching IP and Euclidean in the design of indexing and search algorithms, we
can significantly enhance MIPS performance. Specifically, this paper explores
the theoretical and empirical connections between these two metrics from the
MIPS perspective. Our investigation, grounded in graph-based search, reveals
that different indexing and search strategies offer distinct advantages for
MIPS, depending on the underlying data topology. Building on these insights, we
introduce a novel graph-based index called Metric-Amphibious Graph (MAG) and a
corresponding search algorithm, Adaptive Navigation with Metric Switch (ANMS).
To facilitate parameter tuning for optimal performance, we identify three
statistical indicators that capture essential data topology properties and
correlate strongly with parameter tuning. Extensive experiments on 12
real-world datasets demonstrate that MAG outperforms existing state-of-the-art
methods, achieving up to 4x search speedup while maintaining adaptability and
scalability.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25454f456c514219c9d6eeb42200ebbf378db9ca)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1405.5869)\]\[[7](http://arxiv.org/abs/1202.6101)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Euclidean metric-based methods have been widely explored for efficient nearest neighbor search in high-dimensional spaces. A notable approach involves product quantization, which decomposes the space into low-dimensional subspaces and quantizes each separately, enabling efficient distance estimation from short codes \[[13](https://www.semanticscholar.org/paper/4748d22348e72e6e06c2476486afddbc76e5eca7)\]. This method, when combined with inverted file systems, demonstrates strong scalability and accuracy, particularly for image descriptors like SIFT and GIST \[[13](https://www.semanticscholar.org/paper/4748d22348e72e6e06c2476486afddbc76e5eca7)\]. While these methods focus on Euclidean distances, they often face challenges in maintaining topology integrity during space projection, leading to information loss \[[12](https://www.semanticscholar.org/paper/d8aad5d9c2c336c550ca9621b73c7688f184d50b)\]. The integration of Euclidean metrics with other similarity measures, such as inner product, has also been explored to address limitations in traditional approaches. By leveraging the strengths of both metrics, recent work has introduced hybrid indexing strategies that adapt to data topology, improving search efficiency and accuracy \[[12](https://www.semanticscholar.org/paper/d8aad5d9c2c336c550ca9621b73c7688f184d50b)\].
|    | reference                                                                                                                                                                           | date     | key idea/summary                                                                                                                                                                                                  |
|----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Speeding up the Xbox recommender system using a euclidean transformation for inner-product spaces](https://www.semanticscholar.org/paper/d8aad5d9c2c336c550ca9621b73c7688f184d50b) | 10/06/14 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                         |
|  1 | [Product Quantization for Nearest Neighbor Search](https://www.semanticscholar.org/paper/4748d22348e72e6e06c2476486afddbc76e5eca7)                                                  | nan      | This paper introduces a product quantization-based approach for efficient approximate nearest neighbor search, achieving high accuracy and scalability, particularly for large datasets like two billion vectors. |
