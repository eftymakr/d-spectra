## Related Works

Natural language (NL)-driven table discovery has gained significant attention in recent years due to the increasing availability of tabular data and the need for efficient retrieval mechanisms. Traditional approaches rely on dense vector search pipelines, which involve representation, indexing, and search stages \[[1](http://arxiv.org/abs/2305.02073)\]. However, these methods face limitations, including error accumulation during representation and indexing, and insufficient query-table interaction that hinders semantic alignment \[[1](http://arxiv.org/abs/2305.02073)\]. 

Several works have explored the use of neural networks for table discovery. Neural Enquirer \[[6](http://arxiv.org/abs/1512.00965)\] proposes a neural network architecture to execute natural language queries on knowledge-base tables, enabling the retrieval of answers by leveraging distributed representations and differentiable operations. This work focuses on query execution rather than retrieval, but it highlights the importance of semantic alignment between queries and tables. 

The nlcTables dataset \[[2](http://arxiv.org/abs/2504.15849)\] was introduced to address the challenge of NL-conditional table discovery, where users combine a query table with natural language requirements to refine search results. This dataset includes diverse queries and annotations, providing a benchmark for evaluating table discovery methods. However, existing methods still struggle with semantic alignment and query-table interaction \[[2](http://arxiv.org/abs/2504.15849)\].

Differentiable Search Index (DSI) \[[13](http://arxiv.org/abs/2202.06991)\] represents a novel paradigm for information retrieval, using a single transformer model to perform both indexing and retrieval. This approach eliminates the need for separate indexing and retrieval components, but early versions of DSI faced issues with data distribution mismatch between indexing and retrieval phases \[[3](http://arxiv.org/abs/2206.10128)\]. Subsequent works, such as DSI-QG \[[3](http://arxiv.org/abs/2206.10128)\], proposed indexing strategies that generate synthetic queries to improve alignment between queries and tables. This approach enhances semantic interactions during indexing, which is crucial for accurate retrieval.

The concept of using query generation to improve retrieval has also been explored in cross-lingual dense retrieval \[[11](http://arxiv.org/abs/2305.03950)\]. By generating queries in different languages, models can better align with target languages, improving retrieval effectiveness without requiring additional training data. This technique aligns with the approach used in Birdie, where synthetic queries are generated for each table to enhance query-table interactions.

In addition to query generation, the use of semantic representations has been extensively studied. Semantic table retrieval \[[10](http://arxiv.org/abs/2105.06365)\] investigates the use of multiple semantic spaces and similarity measures to match queries and tables. This work demonstrates the importance of semantic alignment in improving retrieval accuracy, a key challenge in NL-driven table discovery.

The problem of error accumulation during indexing and retrieval has also been addressed in the context of continual learning. The De-DSI framework \[[4](http://arxiv.org/abs/2404.12237)\] introduces a decentralized approach to DSI, allowing for efficient retrieval without direct document access. This approach mitigates error accumulation by maintaining a consistent model structure across distributed shards.

In summary, while traditional dense vector search pipelines have achieved notable success, they face limitations in semantic alignment and error accumulation. Recent works such as DSI \[[13](http://arxiv.org/abs/2202.06991)\], DSI-QG \[[3](http://arxiv.org/abs/2206.10128)\], and Birdie \[[1](http://arxiv.org/abs/2305.02073)\] have explored novel approaches to address these challenges, emphasizing the importance of query-table interaction and error mitigation in improving retrieval accuracy.

References:

1. \[[1](http://arxiv.org/abs/2305.02073)\] Understanding Differential Search Index for Text Retrieval [http://arxiv.org/abs/2305.02073]
2. \[[2](http://arxiv.org/abs/2504.15849)\] nlcTables: A Dataset for Marrying Natural Language Conditions with Table Discovery [http://arxiv.org/abs/2504.15849]
3. \[[3](http://arxiv.org/abs/2206.10128)\] Bridging the Gap Between Indexing and Retrieval for Differentiable Search Index with Query Generation [http://arxiv.org/abs/2206.10128]
4. \[[4](http://arxiv.org/abs/2404.12237)\] De-DSI: Decentralised Differentiable Search Index [http://arxiv.org/abs/2404.12237]
5. \[[5](http://arxiv.org/abs/2502.02788)\] Inducing Diversity in Differentiable Search Indexing [http://arxiv.org/abs/2502.02788]
6. \[[6](http://arxiv.org/abs/1512.00965)\] Neural Enquirer: Learning to Query Tables [http://arxiv.org/abs/1512.00965]
7. \[[7](http://arxiv.org/abs/2209.09207)\] Table Detection in the Wild: A Novel Diverse Table Detection Dataset and Method [http://arxiv.org/abs/2209.09207]
8. \[[8](http://arxiv.org/abs/1208.4016)\] Concept driven framework for Latent Table Discovery [http://arxiv.org/abs/1208.4016]
9. \[[9](http://arxiv.org/abs/2107.09480)\] Learned Sorted Table Search and Static Indexes in Small Model Space [http://arxiv.org/abs/2107.09480]
10. \[[10](http://arxiv.org/abs/2105.06365)\] Semantic Table Retrieval using Keyword and Table Queries [http://arxiv.org/abs/2105.06365]
11. \[[11](http://arxiv.org/abs/2305.03950)\] Augmenting Passage Representations with Query Generation for Enhanced Cross-Lingual Dense Retrieval [http://arxiv.org/abs/2305.03950]
