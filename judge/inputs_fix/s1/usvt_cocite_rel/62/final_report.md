## Related Works

Generative retrieval has emerged as a promising paradigm in information retrieval, shifting from traditional index-based methods to end-to-end neural network models that directly generate document identifiers \[[1](http://arxiv.org/abs/2204.10628)\]. This approach leverages large language models to perform both indexing and retrieval in a unified framework, offering potential improvements in efficiency and integration with generative models \[[1](http://arxiv.org/abs/2204.10628)\]. Prior work has explored various aspects of this paradigm, including the design of retrieval models, the optimization of decoding strategies, and the generalization of models to unseen data.

Several studies have investigated the use of autoregressive models for document retrieval. For instance, SEAL \[[1](http://arxiv.org/abs/2204.10628)\] proposes using ngrams as document identifiers, allowing autoregressive models to generate and score distinctive ngrams, which are then mapped to full passages. This method outperforms prior autoregressive approaches and establishes new state-of-the-art results on the KILT benchmark \[[1](http://arxiv.org/abs/2204.10628)\]. Similarly, CorpusBrain \[[2](http://arxiv.org/abs/2208.07652)\] introduces a pre-trained generative retrieval model that replaces traditional index-retrieve pipelines with a single-step generative model, achieving significant improvements in retrieval performance \[[2](http://arxiv.org/abs/2208.07652)\]. The model is trained on a set of pre-defined tasks and can be fine-tuned for various downstream tasks \[[2](http://arxiv.org/abs/2208.07652)\].

Another line of research focuses on the challenges of generating document identifiers in a constrained manner. For example, GENRE \[[3](http://arxiv.org/abs/2010.00904)\] introduces an autoregressive system for entity retrieval, generating entity names token-by-token while conditioning on the context. This approach mitigates issues related to dense vector representations and memory footprint, enabling efficient and accurate entity retrieval \[[3](http://arxiv.org/abs/2010.00904)\]. Similarly, the Differentiable Search Index (DSI) \[[9](http://arxiv.org/abs/2202.06991)\] represents documents as sequences of document ID tokens, allowing a single transformer model to perform both indexing and retrieval. This paradigm simplifies the retrieval process and enables end-to-end optimization \[[9](http://arxiv.org/abs/2202.06991)\].

The effectiveness of beam search in generative retrieval has also been a topic of investigation. For example, DSI-QG \[[6](http://arxiv.org/abs/2206.10128)\] addresses the issue of data distribution mismatch between indexing and retrieval by generating relevant queries during indexing. These queries help align the document identifiers with the query distribution, improving retrieval performance in both mono-lingual and cross-lingual settings \[[6](http://arxiv.org/abs/2206.10128)\]. Additionally, PAG \[[7](http://arxiv.org/abs/2404.14600)\] introduces a novel decoding approach that guides autoregressive generation through simultaneous decoding, achieving significant improvements in MRR and query latency \[[7](http://arxiv.org/abs/2404.14600)\].

The generalization capabilities of generative retrieval models have also been studied. For example, the paper \[[11](http://arxiv.org/abs/2305.11841)\] investigates how generative retrieval scales to large corpora, finding that synthetic queries are crucial during indexing, and that naive parameter scaling does not always improve performance. These findings highlight the challenges of applying generative retrieval to real-world scenarios \[[11](http://arxiv.org/abs/2305.11841)\]. Furthermore, the work on LTRGR \[[12](http://arxiv.org/abs/2306.15222)\] introduces a learning-to-rank framework for generative retrieval, bridging the gap between autoregressive generation and passage ranking \[[12](http://arxiv.org/abs/2306.15222)\].

In summary, the field of generative retrieval has seen significant advancements, with various approaches addressing the challenges of constraint-based generation, decoding strategies, and generalization to new data. These studies provide a foundation for further research into the theoretical and practical limitations of this paradigm.

References:  
\[[1](http://arxiv.org/abs/2204.10628)\] Autoregressive Search Engines: Generating Substrings as Document Identifiers  
\[[2](http://arxiv.org/abs/2208.07652)\] CorpusBrain: Pre-train a Generative Retrieval Model for Knowledge-Intensive Language Tasks  
\[[3](http://arxiv.org/abs/2010.00904)\] Autoregressive Entity Retrieval  
\[[6](http://arxiv.org/abs/2206.10128)\] Bridging the Gap Between Indexing and Retrieval for Differentiable Search Index with Query Generation  
\[[7](http://arxiv.org/abs/2404.14600)\] Planning Ahead in Generative Retrieval: Guiding Autoregressive Generation through Simultaneous Decoding  
\[[9](http://arxiv.org/abs/2202.06991)\] Transformer Memory as a Differentiable Search Index  
\[[11](http://arxiv.org/abs/2305.11841)\] How Does Generative Retrieval Scale to Millions of Passages?  
\[[12](http://arxiv.org/abs/2306.15222)\] Learning to Rank in Generative Retrieval
## Research papers
### Outline
- [Autoregressive Document Retrieval Models [1 papers]](#category-autoregressive-document-retrieval-models)
- [Generative Retrieval Paradigm Overview [3 papers]](#category-generative-retrieval-paradigm-overview)
- [Efficiency and Performance Optimization [5 papers]](#category-efficiency-and-performance-optimization)
- [Query Generation for Retrieval Alignment [1 papers]](#category-query-generation-for-retrieval-alignment)
- [Scalability of Generative Retrieval Systems [2 papers]](#category-scalability-of-generative-retrieval-systems)
- [Differentiable Search Index Frameworks [2 papers]](#category-differentiable-search-index-frameworks)
- [Learning-to-Rank Approaches in Retrieval [1 papers]](#category-learning-to-rank-approaches-in-retrieval)

### <a id='category-autoregressive-document-retrieval-models'></a>Autoregressive Document Retrieval Models: 1 papers found.
Context: 
	Document 1: [Snippet]: «Knowledge-intensive language tasks require NLP systems to both provide the correct answer and retrieve supporting evidence for it in a given corpus. Autoregressive language models are emerging as the de-facto standard for generating answers, with newer and more powerful systems emerging at an astonishing pace. In this paper we argue that all this (and future) progress can be directly applied to the retrieval problem with minimal intervention to the models' architecture. Previous work has explored ways to partition the search space into hierarchical structures and retrieve documents by autoregressively generating their unique identifier. In this work we propose an alternative that doesn't force any structure in the search space: using all ngrams in a passage as its possible identifiers. This setup allows us to use an autoregressive model to generate and score distinctive ngrams, that are then mapped to full passages through an efficient data structure. Empirically, we show this not only outperforms prior autoregressive approaches but also leads to an average improvement of at least 10 points over more established retrieval solutions for passage-level retrieval on the KILT benchmark, establishing new state-of-the-art downstream performance on some datasets, while using a considerably lighter memory footprint than competing systems. Code and pre-trained models at https://github.com/facebookresearch/SEAL.»
[_citation_number]: «1»
[Category]: «Autoregressive Document Retrieval Models»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2206.10128)\]\[[7](http://arxiv.org/abs/2404.14600)\]\[[8](http://arxiv.org/abs/2311.09134)\]\[[9](http://arxiv.org/abs/2202.06991)\]\[[10](http://arxiv.org/abs/2007.00808)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data
structures with a single large-scale neural network, offering the potential for
improved efficiency and seamless integration with generative large language
models. As an end-to-end paradigm, generative retrieval adopts a learned
differentiable search index to conduct retrieval by directly generating
document identifiers through corpus-specific constrained decoding. The
generalization capabilities of generative retrieval on out-of-distribution
corpora have gathered significant attention.
  In this paper, we examine the inherent limitations of constrained
auto-regressive generation from two essential perspectives: constraints and
beam search. We begin with the Bayes-optimal setting where the generative
retrieval model exactly captures the underlying relevance distribution of all
possible documents. Then we apply the model to specific corpora by simply
adding corpus-specific constraints. Our main findings are two-fold: (i) For the
effect of constraints, we derive a lower bound of the error, in terms of the KL
divergence between the ground-truth and the model-predicted step-wise marginal
distributions. (ii) For the beam search algorithm used during generation, we
reveal that the usage of marginal distributions may not be an ideal approach.
This paper aims to improve our theoretical understanding of the generalization
capabilities of the auto-regressive decoding retrieval paradigm, laying a
foundation for its limitations and inspiring future advancements toward more
robust and generalizable generative retrieval.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2208.07652)\]\[[7](http://arxiv.org/abs/2404.14600)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Autoregressive document retrieval models leverage the power of autoregressive language models to directly generate document identifiers from a corpus, bypassing traditional search index structures \[[1](http://arxiv.org/abs/2204.10628)\]. These models are particularly effective in knowledge-intensive tasks where both accurate answers and supporting evidence retrieval are essential \[[1](http://arxiv.org/abs/2204.10628)\]. Recent work has focused on improving the efficiency and performance of such models by exploring alternative approaches to document retrieval, such as using all ngrams in a passage as potential identifiers \[[1](http://arxiv.org/abs/2204.10628)\]. This method allows for the use of autoregressive models to generate and score distinctive ngrams, which are then mapped to full passages through an efficient data structure \[[1](http://arxiv.org/abs/2204.10628)\]. This approach has shown significant improvements over prior autoregressive methods, achieving an average performance gain of at least 10 points on the KILT benchmark for passage-level retrieval \[[1](http://arxiv.org/abs/2204.10628)\]. The flexibility of these models, combined with their ability to integrate seamlessly with large language models, highlights their potential for future advancements in generative retrieval systems.
|    | reference                                                                                                       | date     | key idea/summary                                                                                                                                                                                                          |
|----|-----------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Autoregressive Search Engines: Generating Substrings as Document Identifiers](http://arxiv.org/abs/2204.10628) | 04/22/22 | The paper proposes an autoregressive approach for passage-level retrieval that uses all ngrams in a passage as identifiers, achieving state-of-the-art performance on the KILT benchmark with a lighter memory footprint. |
### <a id='category-generative-retrieval-paradigm-overview'></a>Generative Retrieval Paradigm Overview: 3 papers found.
Context: 
	Document 1: [Snippet]: «Knowledge-intensive language tasks (KILT) usually require a large body of information to provide correct answers. A popular paradigm to solve this problem is to combine a search system with a machine reader, where the former retrieves supporting evidences and the latter examines them to produce answers. Recently, the reader component has witnessed significant advances with the help of large-scale pre-trained generative models. Meanwhile most existing solutions in the search component rely on the traditional "index-retrieve-then-rank'' pipeline, which suffers from large memory footprint and difficulty in end-to-end optimization. Inspired by recent efforts in constructing model-based IR models, we propose to replace the traditional multi-step search pipeline with a novel single-step generative model, which can dramatically simplify the search process and be optimized in an end-to-end manner.»
[_citation_number]: «2»
[Category]: «Generative Retrieval Paradigm Overview»

	Document 2: [Snippet]: «Entities are at the center of how we represent and aggregate knowledge. For instance, Encyclopedias such as Wikipedia are structured by entities (e.g., one per article). The ability to retrieve such entities given a query is fundamental for knowledge-intensive tasks such as entity linking and open-domain question answering. One way to understand current approaches is as classifiers among atomic labels, one for each entity. Their weight vectors are dense entity representations produced by encoding entity information such as descriptions. This approach leads to several shortcomings: i) context and entity affinity is mainly captured through a vector dot product, potentially missing fine-grained interactions between the two; ii) a large memory footprint is needed to store dense representations when considering large entity sets; iii) an appropriately hard set of negative data has to be subsampled at training time.»
[_citation_number]: «3»
[Category]: «Generative Retrieval Paradigm Overview»

	Document 3: [Snippet]: «Conventional document retrieval techniques are mainly based on the index-retrieve paradigm. It is challenging to optimize pipelines based on this paradigm in an end-to-end manner. As an alternative, generative retrieval represents documents as identifiers (docid) and retrieves documents by generating docids, enabling end-to-end modeling of document retrieval tasks. However, it is an open question how one should define the document identifiers. Current approaches to the task of defining document identifiers rely on fixed rule-based docids, such as the title of a document or the result of clustering BERT embeddings, which often fail to capture the complete semantic information of a document.»
[_citation_number]: «13»
[Category]: «Generative Retrieval Paradigm Overview»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2206.10128)\]\[[7](http://arxiv.org/abs/2404.14600)\]\[[8](http://arxiv.org/abs/2311.09134)\]\[[9](http://arxiv.org/abs/2202.06991)\]\[[10](http://arxiv.org/abs/2007.00808)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data
structures with a single large-scale neural network, offering the potential for
improved efficiency and seamless integration with generative large language
models. As an end-to-end paradigm, generative retrieval adopts a learned
differentiable search index to conduct retrieval by directly generating
document identifiers through corpus-specific constrained decoding. The
generalization capabilities of generative retrieval on out-of-distribution
corpora have gathered significant attention.
  In this paper, we examine the inherent limitations of constrained
auto-regressive generation from two essential perspectives: constraints and
beam search. We begin with the Bayes-optimal setting where the generative
retrieval model exactly captures the underlying relevance distribution of all
possible documents. Then we apply the model to specific corpora by simply
adding corpus-specific constraints. Our main findings are two-fold: (i) For the
effect of constraints, we derive a lower bound of the error, in terms of the KL
divergence between the ground-truth and the model-predicted step-wise marginal
distributions. (ii) For the beam search algorithm used during generation, we
reveal that the usage of marginal distributions may not be an ideal approach.
This paper aims to improve our theoretical understanding of the generalization
capabilities of the auto-regressive decoding retrieval paradigm, laying a
foundation for its limitations and inspiring future advancements toward more
robust and generalizable generative retrieval.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2208.07652)\]\[[7](http://arxiv.org/abs/2404.14600)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer:  
Generative retrieval has emerged as a promising paradigm to replace traditional index-based search systems with end-to-end neural models, offering improved efficiency and seamless integration with large language models \[[13](http://arxiv.org/abs/2304.04171)\]. This approach involves generating document identifiers (docids) directly from queries, bypassing the need for explicit indexing \[[3](http://arxiv.org/abs/2010.00904)\]. However, defining these identifiers remains a challenge, as current methods rely on fixed rule-based docids, such as document titles or BERT embeddings, which may fail to capture complete semantic information \[[13](http://arxiv.org/abs/2304.04171)\]. To address this, GenRet proposes a tokenization learning method that generates short, discrete representations (docids) through a discrete auto-encoding framework, enabling fully end-to-end modeling \[[13](http://arxiv.org/abs/2304.04171)\]. Similarly, CorpusBrain introduces a pre-trained generative retrieval model that encodes all corpus information into its parameters, eliminating the need for additional indexing structures \[[2](http://arxiv.org/abs/2208.07652)\]. Meanwhile, GENRE focuses on entity retrieval by generating entity names token-by-token in an autoregressive manner, conditioned on the context, thereby capturing fine-grained interactions between context and entity names \[[3](http://arxiv.org/abs/2010.00904)\]. These approaches highlight the shift toward more flexible, semantically rich retrieval mechanisms that can generalize across diverse tasks and datasets.
|    | reference                                                                                                                     | date     | key idea/summary                                                                                                                                                                                                                                                                             |
|----|-------------------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [CorpusBrain: Pre-train a Generative Retrieval Model for Knowledge-Intensive Language Tasks](http://arxiv.org/abs/2208.07652) | 08/16/22 | CorpusBrain is a pre-trained generative retrieval model that replaces traditional search pipelines, enabling end-to-end optimization and significant performance improvements on knowledge-intensive language tasks.                                                                         |
|  1 | [Autoregressive Entity Retrieval](http://arxiv.org/abs/2010.00904)                                                            | 10/02/20 | GENRE is a novel system that retrieves entities by generating their unique names token-by-token in an autoregressive fashion, conditioned on the context, addressing limitations of dense representation methods through reduced memory usage and more effective context-entity interaction. |
|  2 | [Learning to Tokenize for Generative Retrieval](http://arxiv.org/abs/2304.04171)                                              | 04/09/23 | GenRet is a document tokenization learning method that enables end-to-end generative retrieval by learning semantic document identifiers (docids) through a discrete auto-encoding framework, achieving state-of-the-art results on multiple benchmark datasets.                             |
### <a id='category-efficiency-and-performance-optimization'></a>Efficiency and Performance Optimization: 5 papers found.
Efficiency and Performance Optimization has been a focal point in recent advancements of generative retrieval models, with multiple studies addressing the limitations of traditional index-retrieve paradigms \[[1](http://arxiv.org/abs/2204.10628)\]. For instance, Neural Corpus Indexer (NCI) introduces an end-to-end deep neural network that unifies training and indexing stages, significantly improving recall performance by generating document identifiers directly for a query \[[4](http://arxiv.org/abs/2206.02743)\]. Similarly, PAG (Paragraph-based Generation) optimizes autoregressive generation of document identifiers through simultaneous decoding, using set-based and sequential identifiers to enhance retrieval accuracy while achieving substantial speed improvements \[[7](http://arxiv.org/abs/2404.14600)\]. Dense retrieval (DR) has also seen improvements through better training mechanisms, such as Approximate Nearest Neighbor Negative Contrastive Estimation (ANCE), which constructs more realistic negative training instances by leveraging an ANN index, thereby resolving distribution discrepancies between training and testing data \[[10](http://arxiv.org/abs/2007.00808)\]. These approaches collectively highlight the importance of optimizing both the retrieval process and the training mechanisms to enhance efficiency and performance in generative retrieval systems.
|    | reference                                                                                                                                  | date     | key idea/summary                                                                                                                                                                                                                                             |
|----|--------------------------------------------------------------------------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [A Neural Corpus Indexer for Document Retrieval](http://arxiv.org/abs/2206.02743)                                                          | 06/06/22 | The paper introduces Neural Corpus Indexer (NCI), an end-to-end deep neural network that improves recall performance in document retrieval by unifying training and indexing stages with a prefix-aware weight-adaptive decoder and tailored techniques.     |
|  1 | [Dense Passage Retrieval for Open-Domain Question Answering](http://arxiv.org/abs/2004.04906)                                              | 04/10/20 | This work demonstrates that dense representations can effectively replace traditional sparse methods like TF-IDF or BM25 for open-domain question answering, achieving significant improvements in passage retrieval accuracy.                               |
|  2 | [Planning Ahead in Generative Retrieval: Guiding Autoregressive Generation through Simultaneous Decoding](http://arxiv.org/abs/2404.14600) | 04/22/24 | PAG is a novel optimization and decoding approach that improves generative retrieval models by guiding autoregressive generation of document identifiers through simultaneous decoding, achieving significant performance and speed improvements.            |
|  3 | [Approximate Nearest Neighbor Negative Contrastive Learning for Dense Text Retrieval](http://arxiv.org/abs/2007.00808)                     | 07/01/20 | ANCE improves dense retrieval by using an Approximate Nearest Neighbor index to generate more realistic negative training instances, resolving the discrepancy between training and testing data distributions and achieving superior performance and speed. |
|  4 | [GERE: Generative Evidence Retrieval for Fact Verification](http://arxiv.org/abs/2204.05511)                                               | 04/12/22 | GERE is a novel system for fact verification that generates evidence in a generative fashion, addressing the limitations of traditional retrieval methods by reducing computational overhead and improving the dynamic selection of relevant evidence.       |
### <a id='category-query-generation-for-retrieval-alignment'></a>Query Generation for Retrieval Alignment: 1 papers found.
Context: 
	Document 1: [Snippet]: «The Differentiable Search Index (DSI) is an emerging paradigm for information retrieval. Unlike traditional retrieval architectures where index and retrieval are two different and separate components, DSI uses a single transformer model to perform both indexing and retrieval. In this paper, we identify and tackle an important issue of current DSI models: the data distribution mismatch that occurs between the DSI indexing and retrieval processes. Specifically, we argue that, at indexing, current DSI methods learn to build connections between the text of long documents and the identifier of the documents, but then retrieval of document identifiers is based on queries that are commonly much shorter than the indexed documents. This problem is further exacerbated when using DSI for cross-lingual retrieval, where document text and query text are in different languages. To address this fundamental problem of current DSI models, we propose a simple yet effective indexing framework for DSI, called DSI-QG. When indexing, DSI-QG represents documents with a number of potentially relevant queries generated by a query generation model and re-ranked and filtered by a cross-encoder ranker. The presence of these queries at indexing allows the DSI models to connect a document identifier to a set of queries, hence mitigating data distribution mismatches present between the indexing and the retrieval phases. Empirical results on popular mono-lingual and cross-lingual passage retrieval datasets show that DSI-QG significantly outperforms the original DSI model.»
[_citation_number]: «6»
[Category]: «Query Generation for Retrieval Alignment»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2206.10128)\]\[[7](http://arxiv.org/abs/2404.14600)\]\[[8](http://arxiv.org/abs/2311.09134)\]\[[9](http://arxiv.org/abs/2202.06991)\]\[[10](http://arxiv.org/abs/2007.00808)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data
structures with a single large-scale neural network, offering the potential for
improved efficiency and seamless integration with generative large language
models. As an end-to-end paradigm, generative retrieval adopts a learned
differentiable search index to conduct retrieval by directly generating
document identifiers through corpus-specific constrained decoding. The
generalization capabilities of generative retrieval on out-of-distribution
corpora have gathered significant attention.
  In this paper, we examine the inherent limitations of constrained
auto-regressive generation from two essential perspectives: constraints and
beam search. We begin with the Bayes-optimal setting where the generative
retrieval model exactly captures the underlying relevance distribution of all
possible documents. Then we apply the model to specific corpora by simply
adding corpus-specific constraints. Our main findings are two-fold: (i) For the
effect of constraints, we derive a lower bound of the error, in terms of the KL
divergence between the ground-truth and the model-predicted step-wise marginal
distributions. (ii) For the beam search algorithm used during generation, we
reveal that the usage of marginal distributions may not be an ideal approach.
This paper aims to improve our theoretical understanding of the generalization
capabilities of the auto-regressive decoding retrieval paradigm, laying a
foundation for its limitations and inspiring future advancements toward more
robust and generalizable generative retrieval.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2208.07652)\]\[[7](http://arxiv.org/abs/2404.14600)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer:  
The category of Query Generation for Retrieval Alignment focuses on addressing the mismatch between indexing and retrieval processes in differentiable search indices (DSI). Current DSI models face challenges due to the discrepancy between the long documents indexed and the short queries used during retrieval, particularly in cross-lingual scenarios \[[6](http://arxiv.org/abs/2206.10128)\]. To mitigate this, DSI-QG introduces a framework where documents are represented with queries generated by a query generation model, which are then re-ranked and filtered by a cross-encoder ranker \[[6](http://arxiv.org/abs/2206.10128)\]. This approach enables the DSI model to connect document identifiers to a set of relevant queries, thereby improving alignment between indexing and retrieval phases. Empirical results demonstrate that this method significantly outperforms traditional DSI models on both mono-lingual and cross-lingual retrieval tasks \[[6](http://arxiv.org/abs/2206.10128)\]. The core idea is to enhance retrieval effectiveness by incorporating query generation during indexing, ensuring that the model is better equipped to handle the distributional differences between indexed documents and retrieval queries.
|    | reference                                                                                                                                | date     | key idea/summary                                                                                                                                                                                                  |
|----|------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Bridging the Gap Between Indexing and Retrieval for Differentiable Search Index with Query Generation](http://arxiv.org/abs/2206.10128) | 06/21/22 | DSI-QG is a novel indexing framework for Differentiable Search Index (DSI) that addresses data distribution mismatches by generating and using relevant queries during indexing to improve retrieval performance. |
### <a id='category-scalability-of-generative-retrieval-systems'></a>Scalability of Generative Retrieval Systems: 2 papers found.
Context: 
	Document 1: [Snippet]: «Recent research has shown that transformer networks can be used as differentiable search indexes by representing each document as a sequence of document ID tokens. These generative retrieval models cast the retrieval problem to a document ID generation problem for each query. Despite their elegant design, existing generative retrieval models only perform well on artificially-constructed and small-scale collections. This paper represents an important milestone in generative retrieval research by showing that generative retrieval models can be trained to perform effectively on large-scale standard retrieval benchmarks. In more detail, we propose RIPOR- an optimization framework for generative retrieval that is designed based on two often-overlooked fundamental design considerations. First, RIPOR introduces a novel prefix-oriented ranking optimization algorithm for accurate estimation of relevance score during sequential document ID generation. Second, RIPOR constructs document IDs based on the relevance associations between queries and documents. Evaluation on MSMARCO and TREC Deep Learning Track reveals that RIPOR surpasses state-of-the-art generative retrieval models by a large margin (e.g., 30.5% MRR improvements on MS MARCO Dev Set).»
[_citation_number]: «8»
[Category]: «Scalability of Generative Retrieval Systems»

	Document 2: [Snippet]: «Popularized by the Differentiable Search Index, the emerging paradigm of generative retrieval re-frames the classic information retrieval problem into a sequence-to-sequence modeling task, forgoing external indices and encoding an entire document corpus within a single Transformer. Although many different approaches have been proposed to improve the effectiveness of generative retrieval, they have only been evaluated on document corpora on the order of 100k in size. We conduct the first empirical study of generative retrieval techniques across various corpus scales, ultimately scaling up to the entire MS MARCO passage ranking task with a corpus of 8.8M passages and evaluating model sizes up to 11B parameters. We uncover several findings about scaling generative retrieval to millions of passages; notably, the central importance of using synthetic queries as document representations during indexing, the ineffectiveness of existing proposed architecture modifications when accounting for compute cost, and the limits of naively scaling model parameters with respect to retrieval performance. While we find that generative retrieval is competitive with state-of-the-art dual encoders on small corpora, scaling to millions of passages remains an important and unsolved challenge. We believe these findings will be valuable for the community to clarify the current state of generative retrieval, highlight the unique challenges, and inspire new research directions.»
[_citation_number]: «11»
[Category]: «Scalability of Generative Retrieval Systems»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2206.10128)\]\[[7](http://arxiv.org/abs/2404.14600)\]\[[8](http://arxiv.org/abs/2311.09134)\]\[[9](http://arxiv.org/abs/2202.06991)\]\[[10](http://arxiv.org/abs/2007.00808)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data
structures with a single large-scale neural network, offering the potential for
improved efficiency and seamless integration with generative large language
models. As an end-to-end paradigm, generative retrieval adopts a learned
differentiable search index to conduct retrieval by directly generating
document identifiers through corpus-specific constrained decoding. The
generalization capabilities of generative retrieval on out-of-distribution
corpora have gathered significant attention.
  In this paper, we examine the inherent limitations of constrained
auto-regressive generation from two essential perspectives: constraints and
beam search. We begin with the Bayes-optimal setting where the generative
retrieval model exactly captures the underlying relevance distribution of all
possible documents. Then we apply the model to specific corpora by simply
adding corpus-specific constraints. Our main findings are two-fold: (i) For the
effect of constraints, we derive a lower bound of the error, in terms of the KL
divergence between the ground-truth and the model-predicted step-wise marginal
distributions. (ii) For the beam search algorithm used during generation, we
reveal that the usage of marginal distributions may not be an ideal approach.
This paper aims to improve our theoretical understanding of the generalization
capabilities of the auto-regressive decoding retrieval paradigm, laying a
foundation for its limitations and inspiring future advancements toward more
robust and generalizable generative retrieval.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2208.07652)\]\[[7](http://arxiv.org/abs/2404.14600)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer:  
The scalability of generative retrieval systems has emerged as a critical area of research, with recent works focusing on overcoming the limitations of existing models when applied to large-scale datasets. While generative retrieval models have shown promise in small-scale settings, their performance on large corpora remains a challenge. For instance, existing models often struggle to generalize effectively when scaling to millions of documents, highlighting the need for more robust optimization strategies \[[11](http://arxiv.org/abs/2305.11841)\]. One notable approach is the introduction of RIPOR, an optimization framework that addresses scalability by incorporating a novel prefix-oriented ranking optimization algorithm and constructing document IDs based on relevance associations between queries and documents \[[8](http://arxiv.org/abs/2311.09134)\]. This framework has demonstrated significant improvements, achieving up to 30.5% MRR improvements on the MS MARCO Dev Set. Additionally, empirical studies have revealed that scaling generative retrieval to large corpora requires careful consideration of factors such as synthetic query usage during indexing and the limitations of naive parameter scaling \[[11](http://arxiv.org/abs/2305.11841)\]. These findings underscore the importance of addressing both architectural and computational challenges to enhance the scalability of generative retrieval systems.
|    | reference                                                                                       | date     | key idea/summary                                                                                                                                                                                                                                                        |
|----|-------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Scalable and Effective Generative Information Retrieval](http://arxiv.org/abs/2311.09134)      | 11/15/23 | RIPOR is an optimization framework for generative retrieval models that improves performance on large-scale benchmarks by introducing a prefix-oriented ranking optimization algorithm and constructing document IDs based on relevance associations.                   |
|  1 | [How Does Generative Retrieval Scale to Millions of Passages?](http://arxiv.org/abs/2305.11841) | 05/19/23 | This paper presents the first empirical study of generative retrieval techniques across large-scale document corpora, revealing challenges in scaling to millions of passages and highlighting the importance of synthetic queries and compute-efficient architectures. |
### <a id='category-differentiable-search-index-frameworks'></a>Differentiable Search Index Frameworks: 2 papers found.
Context: 
	Document 1: [Snippet]: «In this paper, we demonstrate that information retrieval can be accomplished with a single Transformer, in which all information about the corpus is encoded in the parameters of the model. To this end, we introduce the Differentiable Search Index (DSI), a new paradigm that learns a text-to-text model that maps string queries directly to relevant docids; in other words, a DSI model answers queries directly using only its parameters, dramatically simplifying the whole retrieval process. We study variations in how documents and their identifiers are represented, variations in training procedures, and the interplay between models and corpus sizes. Experiments demonstrate that given appropriate design choices, DSI significantly outperforms strong baselines such as dual encoder models. Moreover, DSI demonstrates strong generalization capabilities, outperforming a BM25 baseline in a zero-shot setup.»
[_citation_number]: «9»
[Category]: «Differentiable Search Index Frameworks»

	Document 2: [Snippet]: «Document retrieval has been extensively studied within the index-retrieve framework for decades, which has withstood the test of time. Unfortunately, such a pipelined framework limits the optimization of the final retrieval quality, because indexing and retrieving are separated stages that can not be jointly optimized in an end-to-end manner. In order to unify these two stages, we explore a model-based indexer for document retrieval. Concretely, we propose Ultron, which encodes the knowledge of all documents into the model and aims to directly retrieve relevant documents end-to-end. For the model-based indexer, how to represent docids and how to train the model are two main issues to be explored. Existing solutions suffer from semantically deficient docids and limited supervised data. To tackle these two problems, first, we devise two types of docids that are richer in semantics and easier for model inference. In addition, we propose a three-stage training workflow to capture more knowledge contained in the corpus and associations between queries and docids. Experiments on two public datasets demonstrate the superiority of Ultron over advanced baselines for document retrieval.»
[_citation_number]: «14»
[Category]: «Differentiable Search Index Frameworks»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2206.10128)\]\[[7](http://arxiv.org/abs/2404.14600)\]\[[8](http://arxiv.org/abs/2311.09134)\]\[[9](http://arxiv.org/abs/2202.06991)\]\[[10](http://arxiv.org/abs/2007.00808)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data
structures with a single large-scale neural network, offering the potential for
improved efficiency and seamless integration with generative large language
models. As an end-to-end paradigm, generative retrieval adopts a learned
differentiable search index to conduct retrieval by directly generating
document identifiers through corpus-specific constrained decoding. The
generalization capabilities of generative retrieval on out-of-distribution
corpora have gathered significant attention.
  In this paper, we examine the inherent limitations of constrained
auto-regressive generation from two essential perspectives: constraints and
beam search. We begin with the Bayes-optimal setting where the generative
retrieval model exactly captures the underlying relevance distribution of all
possible documents. Then we apply the model to specific corpora by simply
adding corpus-specific constraints. Our main findings are two-fold: (i) For the
effect of constraints, we derive a lower bound of the error, in terms of the KL
divergence between the ground-truth and the model-predicted step-wise marginal
distributions. (ii) For the beam search algorithm used during generation, we
reveal that the usage of marginal distributions may not be an ideal approach.
This paper aims to improve our theoretical understanding of the generalization
capabilities of the auto-regressive decoding retrieval paradigm, laying a
foundation for its limitations and inspiring future advancements toward more
robust and generalizable generative retrieval.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2208.07652)\]\[[7](http://arxiv.org/abs/2404.14600)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer:  
Recent advancements in differentiable search index frameworks have introduced novel approaches to information retrieval by replacing traditional index structures with end-to-end neural models. These frameworks, such as the Differentiable Search Index (DSI) \[[9](http://arxiv.org/abs/2202.06991)\], aim to encode all corpus information into model parameters, enabling direct query-to-docid mapping without the need for separate indexing stages. This paradigm simplifies the retrieval process and enhances integration with generative models. Similarly, the Ultron framework \[[14](http://arxiv.org/abs/2208.09257)\] proposes a model-based indexer that unifies indexing and retrieval, encoding document knowledge into the model to enable end-to-end retrieval. Both approaches emphasize the importance of semantic-rich document representations and effective training strategies to improve retrieval performance. While DSI focuses on zero-shot generalization and outperforms BM25 baselines, Ultron addresses challenges related to semantically deficient docids and limited supervised data by introducing novel docid representations and a three-stage training workflow. These studies highlight the growing interest in differentiable search index frameworks as a promising direction for improving retrieval efficiency and adaptability to diverse corpora.
|    | reference                                                                                             | date     | key idea/summary                                                                                                                                                                                                                                                                                       |
|----|-------------------------------------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Transformer Memory as a Differentiable Search Index](http://arxiv.org/abs/2202.06991)                | 02/14/22 | The paper introduces the Differentiable Search Index (DSI), a novel paradigm that uses a single Transformer model to directly answer queries by encoding all corpus information into its parameters, significantly simplifying the information retrieval process and outperforming existing baselines. |
|  1 | [Ultron: An Ultimate Retriever on Corpus with a Model-based Indexer](http://arxiv.org/abs/2208.09257) | 08/19/22 | Ultron is a model-based indexer that unifies document retrieval and indexing by encoding document knowledge into a model, enabling end-to-end optimization and improving retrieval quality through semantically rich docids and a three-stage training workflow.                                       |
### <a id='category-learning-to-rank-approaches-in-retrieval'></a>Learning-to-Rank Approaches in Retrieval: 1 papers found.
Context: 
	Document 1: [Snippet]: «Generative retrieval stands out as a promising new paradigm in text retrieval that aims to generate identifier strings of relevant passages as the retrieval target. This generative paradigm taps into powerful generative language models, distinct from traditional sparse or dense retrieval methods. However, only learning to generate is insufficient for generative retrieval. Generative retrieval learns to generate identifiers of relevant passages as an intermediate goal and then converts predicted identifiers into the final passage rank list. The disconnect between the learning objective of autoregressive models and the desired passage ranking target leads to a learning gap. To bridge this gap, we propose a learning-to-rank framework for generative retrieval, dubbed LTRGR. LTRGR enables generative retrieval to learn to rank passages directly, optimizing the autoregressive model toward the final passage ranking target via a rank loss. This framework only requires an additional learning-to-rank training phase to enhance current generative retrieval systems and does not add any burden to the inference stage. We conducted experiments on three public benchmarks, and the results demonstrate that LTRGR achieves state-of-the-art performance among generative retrieval methods. The code and checkpoints are released at https://github.com/liyongqi67/LTRGR.»
[_citation_number]: «12»
[Category]: «Learning-to-Rank Approaches in Retrieval»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2206.10128)\]\[[7](http://arxiv.org/abs/2404.14600)\]\[[8](http://arxiv.org/abs/2311.09134)\]\[[9](http://arxiv.org/abs/2202.06991)\]\[[10](http://arxiv.org/abs/2007.00808)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data structures with a single large-scale neural network, offering the potential for improved efficiency and seamless integration with generative large language models. As an end-to-end paradigm, generative retrieval adopts a learned differentiable search index to conduct retrieval by directly generating document identifiers through corpus-specific constrained decoding. The generalization capabilities of generative retrieval on out-of-distribution corpora have gathered significant attention.
  In this paper, we examine the inherent limitations of constrained auto-regressive generation from two essential perspectives: constraints and beam search. We begin with the Bayes-optimal setting where the generative retrieval model exactly captures the underlying relevance distribution of all possible documents. Then we apply the model to specific corpora by simply adding corpus-specific constraints. Our main findings are two-fold: (i) For the effect of constraints, we derive a lower bound of the error, in terms of the KL divergence between the ground-truth and the model-predicted step-wise marginal distributions. (ii) For the beam search algorithm used during generation, we reveal that the usage of marginal distributions may not be an ideal approach.
This paper aims to improve our theoretical understanding of the generalization capabilities of the auto-regressive decoding retrieval paradigm, laying a foundation for its limitations and inspiring future advancements toward more robust and generalizable generative retrieval.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2208.07652)\]\[[7](http://arxiv.org/abs/2404.14600)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Learning-to-rank approaches in retrieval have gained significant traction as a means to improve the effectiveness of generative retrieval systems \[[12](http://arxiv.org/abs/2306.15222)\]. These frameworks aim to bridge the gap between the autoregressive generation process and the final goal of ranking relevant passages \[[12](http://arxiv.org/abs/2306.15222)\]. Traditional generative retrieval methods often focus solely on generating identifiers of relevant documents, which can lead to a misalignment between the model's learning objective and the desired ranking outcome \[[12](http://arxiv.org/abs/2306.15222)\]. To address this, learning-to-rank frameworks such as LTRGR have been proposed, which directly optimize the autoregressive model toward the final passage ranking target by incorporating a rank loss during training \[[12](http://arxiv.org/abs/2306.15222)\]. This approach not only enhances the performance of generative retrieval systems but also ensures that the model is better aligned with the desired retrieval outcomes \[[12](http://arxiv.org/abs/2306.15222)\]. By introducing an additional learning-to-rank training phase, these frameworks can significantly improve the state-of-the-art performance of generative retrieval without imposing additional computational burdens during inference \[[12](http://arxiv.org/abs/2306.15222)\].
|    | reference                                                                   | date     | key idea/summary                                                                                                                                                                                                            |
|----|-----------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Learning to Rank in Generative Retrieval](http://arxiv.org/abs/2306.15222) | 06/27/23 | LTRGR is a learning-to-rank framework for generative retrieval that bridges the learning gap between autoregressive models and passage ranking by optimizing the model toward the final ranking target through a rank loss. |
