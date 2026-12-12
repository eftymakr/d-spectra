## Related Works

Generative retrieval has emerged as a promising paradigm in information retrieval, offering a shift from traditional index-based methods to end-to-end neural models that directly generate document identifiers \[[1](http://arxiv.org/abs/2404.14851)\]. This approach leverages large language models to perform both indexing and retrieval, enabling seamless integration with generative tasks \[[12](http://arxiv.org/abs/2204.10628)\]. Early work on differentiable search indexes (DSI) demonstrated that a single transformer model could encode all document information, allowing queries to be mapped directly to relevant document identifiers \[[13](http://arxiv.org/abs/2202.06991)\]. This paradigm has been further refined with methods like Neural Corpus Indexer (NCI), which introduces a prefix-aware weight-adaptive decoder to enhance recall performance \[[5](http://arxiv.org/abs/2206.02743)\]. Similarly, the Generative Retrieval (GenIR) framework explores how generative models can be used to directly generate document identifiers, improving retrieval efficiency \[[1](http://arxiv.org/abs/2404.14851)\].

The use of autoregressive models for retrieval has also been explored in the context of entity retrieval, where systems like GENRE generate entity names token-by-token, capturing fine-grained interactions between context and entities \[[3](http://arxiv.org/abs/2010.00904)\]. This approach has been extended to document retrieval with methods like GenRet, which learns to tokenize documents into semantic identifiers using an auto-encoding framework \[[4](http://arxiv.org/abs/2304.04171)\]. These models address limitations of traditional methods by enabling end-to-end training and reducing memory footprints \[[4](http://arxiv.org/abs/2304.04171)\].

A key challenge in generative retrieval is the generalization to out-of-distribution data, which has been examined in works like "On the Robustness of Generative Information Retrieval Models" \[[18](http://arxiv.org/abs/2412.18768)\]. This paper highlights the need for improved robustness in generative retrieval models, particularly in handling unseen queries and expanding corpora. Additionally, the paper "Generative Retrieval Meets Multi-Graded Relevance" \[[10](http://arxiv.org/abs/2409.18409)\] extends generative retrieval to accommodate multi-graded relevance, introducing a framework that ensures relevant and distinct identifiers while incorporating information about relevance grades during training.

The interplay between generative retrieval and dense retrieval has also been analyzed, with studies showing that generative retrieval can be viewed as a special case of multi-vector dense retrieval \[[11](http://arxiv.org/abs/2404.00684)\]. This insight has led to the development of models like Tied-Atomic, which integrates techniques from dense retrieval to improve scalability and update efficiency \[[14](http://arxiv.org/abs/2306.11397)\]. Furthermore, the "Auto Search Indexer for End-to-End Document Retrieval" \[[8](http://arxiv.org/abs/2310.12455)\] proposes a fully end-to-end paradigm that automatically learns document identifiers and performs retrieval without relying on preprocessed identifiers.

Recent advances in continual learning for generative retrieval have also been explored, with methods like CLEVER enabling incremental indexing of new documents while preserving query performance \[[17](http://arxiv.org/abs/2308.14968)\]. These developments highlight the ongoing efforts to improve the robustness, scalability, and adaptability of generative retrieval models.

References:  
\[[1](http://arxiv.org/abs/2404.14851)\] http://arxiv.org/abs/2404.14851  
\[[3](http://arxiv.org/abs/2010.00904)\] http://arxiv.org/abs/2010.00904  
\[[4](http://arxiv.org/abs/2304.04171)\] http://arxiv.org/abs/2304.04171  
\[[5](http://arxiv.org/abs/2206.02743)\] http://arxiv.org/abs/2206.02743  
\[[10](http://arxiv.org/abs/2409.18409)\] http://arxiv.org/abs/2409.18409  
\[[11](http://arxiv.org/abs/2404.00684)\] http://arxiv.org/abs/2404.00684  
\[[13](http://arxiv.org/abs/2202.06991)\] http://arxiv.org/abs/2202.06991  
\[[14](http://arxiv.org/abs/2306.11397)\] http://arxiv.org/abs/2306.11397  
\[[17](http://arxiv.org/abs/2308.14968)\] http://arxiv.org/abs/2308.14968  
\[[18](http://arxiv.org/abs/2412.18768)\] http://arxiv.org/abs/2412.18768
