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
## Research papers
### Outline
- [Generative Retrieval Paradigm [8 papers]](#category-generative-retrieval-paradigm)
- [Dense Retrieval and Generative Retrieval Relationship [5 papers]](#category-dense-retrieval-and-generative-retrieval-relationship)
- [End-to-End Neural Retrieval Models [3 papers]](#category-end-to-end-neural-retrieval-models)
- [Differentiable Search Indexes [7 papers]](#category-differentiable-search-indexes)
- [Multi-Graded Relevance in Retrieval [1 papers]](#category-multi-graded-relevance-in-retrieval)
- [Continual Learning in Retrieval [1 papers]](#category-continual-learning-in-retrieval)
- [Out-of-Distribution Generalization [2 papers]](#category-out-of-distribution-generalization)
- [Constrained Auto-Regressive Generation [2 papers]](#category-constrained-auto-regressive-generation)
- [Beam Search in Retrieval [1 papers]](#category-beam-search-in-retrieval)

### <a id='category-generative-retrieval-paradigm'></a>Generative Retrieval Paradigm: 8 papers found.
Generative retrieval, as a novel paradigm in information retrieval, shifts from traditional indexing-based methods to leveraging large language models (LLMs) for directly generating document identifiers \[[1](http://arxiv.org/abs/2404.14851)\]. This approach allows for more flexible and efficient retrieval, bypassing the need for explicit indexing \[[1](http://arxiv.org/abs/2404.14851)\]. Several studies have explored different aspects of this paradigm, such as generating entity names \[[2](http://arxiv.org/abs/2105.02274)\], improving retrieval through learning-to-rank frameworks \[[3](http://arxiv.org/abs/2010.00904)\], and using autoregressive models to generate identifiers from ngrams \[[4](http://arxiv.org/abs/2304.04171)\]. Additionally, methods like Few-Shot GR have been proposed to reduce training overhead by relying on prompting rather than fine-tuning \[[5](http://arxiv.org/abs/2206.02743)\]. Nonparametric Decoding (Np Decoding) has also been introduced to enhance model capacity by utilizing external memory alongside model parameters \[[6](http://arxiv.org/abs/2306.15222)\]. Furthermore, PAG has been developed to improve generative retrieval through simultaneous decoding and set-based identifiers, achieving significant performance gains \[[7](http://arxiv.org/abs/2206.10128)\]. These advancements highlight the ongoing efforts to refine generative retrieval, addressing limitations in training efficiency, memory usage, and generalization capabilities \[[1](http://arxiv.org/abs/2404.14851)\]\[[2](http://arxiv.org/abs/2105.02274)\]\[[3](http://arxiv.org/abs/2010.00904)\]\[[4](http://arxiv.org/abs/2304.04171)\]\[[5](http://arxiv.org/abs/2206.02743)\]\[[6](http://arxiv.org/abs/2306.15222)\]\[[7](http://arxiv.org/abs/2206.10128)\].
|    | reference                                                                                                                                    |   date | key idea/summary                                                                                                                                                                                                                                           |
|----|----------------------------------------------------------------------------------------------------------------------------------------------|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [From Matching to Generation: A Survey on Generative Information
  Retrieval](http://arxiv.org/abs/2404.14851)                               |    nan | This paper provides a comprehensive review of the latest advancements in Generative Information Retrieval (GenIR), covering generative document retrieval, reliable response generation, and challenges in the field.                                      |
|  1 | [Autoregressive Entity Retrieval](http://arxiv.org/abs/2010.00904)                                                                           |    nan | GENRE is a novel system that retrieves entities by generating their unique names token-by-token in an autoregressive fashion, addressing limitations of dense representation methods through reduced memory usage and improved context-entity interaction. |
|  2 | [Learning to Rank in Generative Retrieval](http://arxiv.org/abs/2306.15222)                                                                  |    nan | LTRGR is a learning-to-rank framework for generative retrieval that bridges the learning gap between autoregressive models and passage ranking by optimizing toward the final ranking target.                                                              |
|  3 | [Autoregressive Search Engines: Generating Substrings as Document
  Identifiers](http://arxiv.org/abs/2204.10628)                            |    nan | This paper proposes an autoregressive approach for passage-level retrieval by using all ngrams in a passage as identifiers, achieving state-of-the-art performance with a lighter memory footprint.                                                        |
|  4 | [Generative Retrieval with Few-shot Indexing](http://arxiv.org/abs/2408.02152)                                                               |    nan | Few-Shot GR is a novel generative retrieval framework that uses prompting to generate docids for documents without training, enabling efficient and dynamic retrieval with superior performance compared to training-based methods.                        |
|  5 | [Nonparametric Decoding for Generative Retrieval](http://arxiv.org/abs/2210.02068)                                                           |    nan | Nonparametric Decoding (Np Decoding) enhances generative retrieval models by using external nonparametric contextualized vocab embeddings, improving performance across multiple datasets and settings.                                                    |
|  6 | [Planning Ahead in Generative Retrieval: Guiding Autoregressive
  Generation through Simultaneous Decoding](http://arxiv.org/abs/2404.14600) |    nan | PAG is a novel optimization and decoding approach that improves generative retrieval models by using set-based and sequential identifiers, achieving significant performance gains and speed improvements.                                                 |
|  7 | [UniGen: A Unified Generative Framework for Retrieval and Question
  Answering with Large Language Models](http://arxiv.org/abs/2312.11036)  |    nan | UniGen is a unified generative framework that integrates Generative Document Retrieval and Grounded Answer Generation into a single model, improving performance through shared encoders, distinct decoders, and iterative enhancement.                    |
### <a id='category-dense-retrieval-and-generative-retrieval-relationship'></a>Dense Retrieval and Generative Retrieval Relationship: 5 papers found.
Generative retrieval, as a paradigm that replaces traditional search index data structures with a single large-scale neural network, has garnered significant attention for its potential to improve efficiency and integration with generative large language models \[[1](http://arxiv.org/abs/2404.14851)\]. This approach leverages a learned differentiable search index to directly generate document identifiers through corpus-specific constrained decoding \[[1](http://arxiv.org/abs/2404.14851)\]. However, generative retrieval faces challenges in updating the index and scaling to large collections \[[3](http://arxiv.org/abs/2010.00904)\]. Prior work has shown that generative retrieval can be conceptually viewed as a bi-encoder for dense retrieval, as it decomposes the retrieval process into dot products between query and document vectors, similar to dense retrieval \[[3](http://arxiv.org/abs/2010.00904)\]. Additionally, generative retrieval exhibits behavior analogous to hierarchical search within a tree index when using hierarchical semantic identifiers \[[2](http://arxiv.org/abs/2105.02274)\]. Despite these insights, the relationship between generative retrieval and other retrieval methods, particularly dense retrieval, remains an active area of research \[[2](http://arxiv.org/abs/2105.02274)\]. Recent studies have proposed hybrid approaches, such as Generative Dense Retrieval (GDR), which combine the deep interaction of generative retrieval with the scalability of dense retrieval by employing a coarse-to-fine matching process \[[4](http://arxiv.org/abs/2304.04171)\]. These efforts aim to address the limitations of pure generative retrieval, such as poor memory accuracy and increased memory confusion with larger corpora \[[4](http://arxiv.org/abs/2304.04171)\]. Furthermore, the integration of generative retrieval with retrieval-augmented generation (RAG) has been explored to enhance factual accuracy in knowledge-intensive tasks by leveraging external corpora and improving end-to-end effectiveness \[[5](http://arxiv.org/abs/2206.02743)\]. Overall, the field is moving toward more robust and generalizable generative retrieval systems that balance the strengths of both generative and dense retrieval approaches \[[1](http://arxiv.org/abs/2404.14851)\].
|    | reference                                                                                                               |   date | key idea/summary                                                                                                                                                                                                                                             |
|----|-------------------------------------------------------------------------------------------------------------------------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Rethinking Search: Making Domain Experts out of Dilettantes](http://arxiv.org/abs/2105.02274)                          |    nan | This paper explores the integration of classical information retrieval systems and pre-trained language models to develop systems that can provide reliable, justifiable domain expert advice.                                                               |
|  1 | [Generative Retrieval as Multi-Vector Dense Retrieval](http://arxiv.org/abs/2404.00684)                                 |    nan | Generative retrieval can be understood as a special case of multi-vector dense retrieval, as both methods share a common framework for measuring relevance through query-document vector products and an alignment matrix.                                   |
|  2 | [Generative Retrieval as Dense Retrieval](http://arxiv.org/abs/2306.11397)                                              |    nan | The paper introduces Tied-Atomic, a new variant of generative retrieval that addresses updating and scaling issues by incorporating techniques from dense retrieval, maintaining retrieval effectiveness on large datasets.                                  |
|  3 | [Generative Dense Retrieval: Memory Can Be a Burden](http://arxiv.org/abs/2401.10487)                                   |    nan | Generative Dense Retrieval (GDR) improves upon Generative Retrieval by combining coarse-to-fine matching and memorizing-free mechanisms to enhance accuracy, scalability, and efficiency in document retrieval.                                              |
|  4 | [CorpusLM: Towards a Unified Language Model on Corpus for
  Knowledge-Intensive Tasks](http://arxiv.org/abs/2402.01176) |    nan | CorpusLM is a unified language model that improves knowledge-intensive tasks by integrating generative retrieval, closed-book generation, and RAG through a unified decoding process, achieving superior performance in both retrieval and downstream tasks. |
### <a id='category-end-to-end-neural-retrieval-models'></a>End-to-End Neural Retrieval Models: 3 papers found.
Context: 
	Document 1: [Category]: «End-to-End Neural Retrieval Models»
[_citation_number]: «4»
[Snippet]: «Conventional document retrieval techniques are mainly based on the
index-retrieve paradigm. It is challenging to optimize pipelines based on this
paradigm in an end-to-end manner. As an alternative, generative retrieval
represents documents as identifiers (docid) and retrieves documents by
generating docids, enabling end-to-end modeling of document retrieval tasks.
However, it is an open question how one should define the document identifiers.
Current approaches to the task of defining document identifiers rely on fixed
rule-based docids, such as the title of a document or the result of clustering
BERT embeddings, which often fail to capture the complete semantic information
of a document. We propose GenRet, a document tokenization learning method to
address the challenge of defining document identifiers for generative
retrieval. GenRet learns to tokenize documents into short discrete
representations (i.e., docids) via a discrete auto-encoding approach. Three
components are included in GenRet: (i) a tokenization model that produces
docids for documents; (ii) a reconstruction model that learns to reconstruct a
document based on a docid; and (iii) a sequence-to-sequence retrieval model
that generates relevant document identifiers directly for a designated query.
By using an auto-encoding framework, GenRet learns semantic docids in a fully
end-to-end manner. We also develop a progressive training scheme to capture the
autoregressive nature of docids and to stabilize training. We conduct
experiments on the NQ320K, MS MARCO, and BEIR datasets to assess the
effectiveness of GenRet. GenRet establishes the new state-of-the-art on the
NQ320K dataset. Especially, compared to generative retrieval baselines, GenRet
can achieve significant improvements on the unseen documents. GenRet also
outperforms comparable baselines on MS MARCO and BEIR, demonstrating the
method's generalizability.»

	Document 2: [Category]: «End-to-End Neural Retrieval Models»
[_citation_number]: «5»
[Snippet]: «Current state-of-the-art document retrieval solutions mainly follow an
index-retrieve paradigm, where the index is hard to be directly optimized for
the final retrieval target. In this paper, we aim to show that an end-to-end
deep neural network unifying training and indexing stages can significantly
improve the recall performance of traditional methods. To this end, we propose
Neural Corpus Indexer (NCI), a sequence-to-sequence network that generates
relevant document identifiers directly for a designated query. To optimize the
recall performance of NCI, we invent a prefix-aware weight-adaptive decoder
architecture, and leverage tailored techniques including query generation,
semantic document identifiers, and consistency-based regularization. Empirical
studies demonstrated the superiority of NCI on two commonly used academic
benchmarks, achieving +21.4% and +16.8% relative enhancement for Recall@1 on
NQ320k dataset and R-Precision on TriviaQA dataset, respectively, compared to
the best baseline method.»

	Document 3: [Category]: «End-to-End Neural Retrieval Models»
[_citation_number]: «8»
[Snippet]: «Generative retrieval, which is a new advanced paradigm for document
retrieval, has recently attracted research interests, since it encodes all
documents into the model and directly generates the retrieved documents.
However, its power is still underutilized since it heavily relies on the
"preprocessed" document identifiers (docids), thus limiting its retrieval
performance and ability to retrieve new documents. In this paper, we propose a
novel fully end-to-end retrieval paradigm. It can not only end-to-end learn the
best docids for existing and new documents automatically via a semantic
indexing module, but also perform end-to-end document retrieval via an
encoder-decoder-based generative model, namely Auto Search Indexer (ASI).
Besides, we design a reparameterization mechanism to combine the above two
modules into a joint optimization framework. Extensive experimental results
demonstrate the superiority of our model over advanced baselines on both public
and industrial datasets and also verify the ability to deal with new documents.»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2306.15222)\]\[[7](http://arxiv.org/abs/2206.10128)\]\[[8](http://arxiv.org/abs/2310.12455)\]\[[9](http://arxiv.org/abs/2305.15115)\]\[[10](http://arxiv.org/abs/2409.18409)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2105.02274)\]\[[7](http://arxiv.org/abs/2206.10128)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
End-to-end neural retrieval models have emerged as a promising alternative to traditional index-retrieve paradigms, aiming to unify training and indexing stages for improved performance \[[1](http://arxiv.org/abs/2404.14851)\]. Generative retrieval, a key approach within this category, represents documents as identifiers (docids) and retrieves them by generating these identifiers directly from queries, enabling fully end-to-end modeling \[[2](http://arxiv.org/abs/2105.02274)\]. However, defining effective docids remains a challenge, as existing methods rely on rule-based or preprocessed identifiers that may fail to capture complete semantic information \[[3](http://arxiv.org/abs/2010.00904)\]. To address this, GenRet introduces a discrete auto-encoding framework to learn semantic docids through tokenization, reconstruction, and sequence-to-sequence retrieval models \[[1](http://arxiv.org/abs/2404.14851)\]. Similarly, Neural Corpus Indexer (NCI) proposes a sequence-to-sequence network that generates relevant docids directly for queries, incorporating a prefix-aware weight-adaptive decoder and semantic document identifiers to enhance recall \[[2](http://arxiv.org/abs/2105.02274)\]. Another approach, Auto Search Indexer (ASI), combines semantic indexing and encoder-decoder-based generative models to enable end-to-end learning of docids for both existing and new documents, supported by a reparameterization mechanism for joint optimization \[[3](http://arxiv.org/abs/2010.00904)\]. These models highlight the potential of end-to-end paradigms to improve generalization and handle unseen data, though challenges remain in optimizing constrained auto-regressive generation and beam search algorithms \[[1](http://arxiv.org/abs/2404.14851)\].
|    | reference                                                                                |   date | key idea/summary                                                                                                                                                                                                                                       |
|----|------------------------------------------------------------------------------------------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Learning to Tokenize for Generative Retrieval](http://arxiv.org/abs/2304.04171)         |    nan | GenRet is a document tokenization learning method that generates semantic document identifiers (docids) through a discrete auto-encoding framework, enabling end-to-end generative retrieval with improved performance on multiple datasets.           |
|  1 | [A Neural Corpus Indexer for Document Retrieval](http://arxiv.org/abs/2206.02743)        |    nan | The paper introduces Neural Corpus Indexer (NCI), an end-to-end deep neural network that improves recall performance in document retrieval by unifying training and indexing stages with a prefix-aware weight-adaptive decoder architecture.          |
|  2 | [Auto Search Indexer for End-to-End Document Retrieval](http://arxiv.org/abs/2310.12455) |    nan | The paper introduces Auto Search Indexer (ASI), a fully end-to-end retrieval paradigm that automatically learns optimal document identifiers and performs generative document retrieval, improving performance and handling new documents effectively. |
### <a id='category-differentiable-search-indexes'></a>Differentiable Search Indexes: 7 papers found.
Differentiable Search Indexes (DSI) represent a paradigm shift in information retrieval, where a single transformer model is used to both index and retrieve documents by directly mapping queries to document identifiers \[[3](http://arxiv.org/abs/2010.00904)\]. This approach eliminates the need for separate indexing and retrieval components, simplifying the retrieval process \[[13](http://arxiv.org/abs/2202.06991)\]. However, existing DSI models face challenges such as data distribution mismatches between indexing and retrieval phases, particularly in cross-lingual settings \[[1](http://arxiv.org/abs/2404.14851)\]. To address these issues, researchers have proposed various improvements, such as DSI-QG, which generates and re-ranks queries during indexing to better align with retrieval queries \[[1](http://arxiv.org/abs/2404.14851)\]. Additionally, the Semantic-Enhanced DSI (SE-DSI) model incorporates cognitive psychology-inspired strategies to enhance document memorization through elaborative descriptions and rehearsal contents \[[2](http://arxiv.org/abs/2105.02274)\]. Furthermore, the IncDSI method enables real-time addition of new documents without retraining the entire model, making DSI more adaptable to dynamic data \[[5](http://arxiv.org/abs/2206.02743)\]. Despite these advancements, generative retrieval models still face limitations in scalability and generalization, prompting further research into optimization frameworks like RIPOR, which improves performance on large-scale benchmarks \[[4](http://arxiv.org/abs/2304.04171)\]. These developments highlight the ongoing efforts to refine DSI models for better efficiency, accuracy, and adaptability in real-world applications.
|    | reference                                                                                                                                  |   date | key idea/summary                                                                                                                                                                                                                                                  |
|----|--------------------------------------------------------------------------------------------------------------------------------------------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Bridging the Gap Between Indexing and Retrieval for Differentiable
  Search Index with Query Generation](http://arxiv.org/abs/2206.10128) |    nan | DSI-QG is an indexing framework for Differentiable Search Index (DSI) models that addresses data distribution mismatches by generating and using relevant queries during indexing to improve retrieval performance.                                               |
|  1 | [Semantic-Enhanced Differentiable Search Index Inspired by Learning
  Strategies](http://arxiv.org/abs/2305.15115)                         |    nan | The Semantic-Enhanced DSI model (SE-DSI) improves document retrieval by incorporating semantic features and elaborative descriptions inspired by cognitive psychology strategies, leading to better retrieval performance than existing methods.                  |
|  2 | [Transformer Memory as a Differentiable Search Index](http://arxiv.org/abs/2202.06991)                                                     |    nan | The paper introduces the Differentiable Search Index (DSI), a novel paradigm that uses a single Transformer model to directly answer queries by encoding all corpus information into its parameters, significantly simplifying the information retrieval process. |
|  3 | [Scalable and Effective Generative Information Retrieval](http://arxiv.org/abs/2311.09134)                                                 |    nan | This paper introduces RIPOR, an optimization framework for generative retrieval models that addresses key limitations in document ID generation and relevance scoring, achieving significant improvements on large-scale benchmarks.                              |
|  4 | [IncDSI: Incrementally Updatable Document Retrieval](http://arxiv.org/abs/2307.10323)                                                      |    nan | IncDSI is a method that allows real-time addition of new documents to differentiable search index models without retraining, enabling dynamic updates to document retrieval systems.                                                                              |
|  5 | [Constructing Tree-based Index for Efficient and Effective Dense
  Retrieval](http://arxiv.org/abs/2304.11943)                             |    nan | JTR proposes a joint optimization approach for tree-based indexing and query encoding in dense retrieval, achieving better retrieval performance and system efficiency compared to existing methods.                                                              |
|  6 | [Joint Optimization of Tree-based Index and Deep Model for Recommender
  Systems](http://arxiv.org/abs/1902.07565)                         |    nan | The paper proposes a joint optimization framework that simultaneously learns the tree index structure and user preference prediction model to improve recommendation accuracy in large-scale industrial recommender systems.                                      |
### <a id='category-multi-graded-relevance-in-retrieval'></a>Multi-Graded Relevance in Retrieval: 1 papers found.
Context: 
	Document 1: [Category]: «Multi-Graded Relevance in Retrieval»
[_citation_number]: «10»
[Snippet]: «Generative retrieval represents a novel approach to information retrieval. It uses an encoder-decoder architecture to directly produce relevant document identifiers (docids) for queries. While this method offers benefits, current approaches are limited to scenarios with binary relevance data, overlooking the potential for documents to have multi-graded relevance. Extending generative retrieval to accommodate multi-graded relevance poses challenges, including the need to reconcile likelihood probabilities for docid pairs and the possibility of multiple relevant documents sharing the same identifier. To address these challenges, we introduce a framework called GRaded Generative Retrieval (GR$^2$). GR$^2$ focuses on two key components: ensuring relevant and distinct identifiers, and implementing multi-graded constrained contrastive training. First, we create identifiers that are both semantically relevant and sufficiently distinct to represent individual documents effectively. This is achieved by jointly optimizing the relevance and distinctness of docids through a combination of docid generation and autoencoder models. Second, we incorporate information about the relationship between relevance grades to guide the training process. We use a constrained contrastive training strategy to bring the representations of queries and the identifiers of their relevant documents closer together, based on their respective relevance grades. Extensive experiments on datasets with both multi-graded and binary relevance demonstrate the effectiveness of GR$^2$.»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2306.15222)\]\[[7](http://arxiv.org/abs/2206.10128)\]\[[8](http://arxiv.org/abs/2310.12455)\]\[[9](http://arxiv.org/abs/2305.15115)\]\[[10](http://arxiv.org/abs/2409.18409)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data structures with a single large-scale neural network, offering the potential for improved efficiency and seamless integration with generative large language models. As an end-to-end paradigm, generative retrieval adopts a learned differentiable search index to conduct retrieval by directly generating document identifiers through corpus-specific constrained decoding. The generalization capabilities of generative retrieval on out-of-distribution corpora have gathered significant attention. In this paper, we examine the inherent limitations of constrained auto-regressive generation from two essential perspectives: constraints and beam search. We begin with the Bayes-optimal setting where the generative retrieval model exactly captures the underlying relevance distribution of all possible documents. Then we apply the model to specific corpora by simply adding corpus-specific constraints. Our main findings are two-fold: (i) For the effect of constraints, we derive a lower bound of the error, in terms of the KL divergence between the ground-truth and the model-predicted step-wise marginal distributions. (ii) For the beam search algorithm used during generation, we reveal that the usage of marginal distributions may not be an ideal approach. This paper aims to improve our theoretical understanding of the generalization capabilities of the auto-regressive decoding retrieval paradigm, laying a foundation for its limitations and inspiring future advancements toward more robust and generalizable generative retrieval.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2105.02274)\]\[[7](http://arxiv.org/abs/2206.10128)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
The category of "Multi-Graded Relevance in Retrieval" addresses the limitations of current generative retrieval methods that are primarily designed for binary relevance scenarios \[[10](http://arxiv.org/abs/2409.18409)\]. These methods, while effective in certain contexts, fail to account for the nuanced and multi-graded nature of document relevance, which can vary continuously rather than being strictly binary \[[10](http://arxiv.org/abs/2409.18409)\]. This limitation is particularly problematic in real-world applications where user intent and document relevance are often more complex and require finer-grained distinctions \[[10](http://arxiv.org/abs/2409.18409)\]. To overcome these challenges, recent work has introduced frameworks such as GR$^2$ (GRaded Generative Retrieval), which extends generative retrieval to handle multi-graded relevance by incorporating both semantic relevance and distinctness in document identifiers \[[10](http://arxiv.org/abs/2409.18409)\]. This approach involves jointly optimizing relevance and distinctness through a combination of docid generation and autoencoder models, ensuring that each document is represented effectively while maintaining the integrity of relevance judgments \[[10](http://arxiv.org/abs/2409.18409)\]. Additionally, GR$^2$ introduces a multi-graded constrained contrastive training strategy that leverages the relationship between relevance grades to refine the alignment between queries and their relevant documents \[[10](http://arxiv.org/abs/2409.18409)\]. These advancements highlight the growing interest in enhancing generative retrieval to better capture the complexity of relevance judgments, aligning with broader efforts to improve the generalization and robustness of retrieval systems \[[10](http://arxiv.org/abs/2409.18409)\].
|    | reference                                                                            |   date | key idea/summary                                                                                                                                                                                                                   |
|----|--------------------------------------------------------------------------------------|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Generative Retrieval Meets Multi-Graded Relevance](http://arxiv.org/abs/2409.18409) |    nan | GR$^2$ is a framework that extends generative retrieval to handle multi-graded relevance by ensuring semantically relevant and distinct document identifiers and using constrained contrastive training based on relevance grades. |
### <a id='category-continual-learning-in-retrieval'></a>Continual Learning in Retrieval: 1 papers found.
Context: 
	Document 1: [Category]: «Continual Learning in Retrieval»
[_citation_number]: «17»
[Snippet]: «Generative retrieval (GR) directly predicts the identifiers of relevant documents (i.e., docids) based on a parametric model. It has achieved solid performance on many ad-hoc retrieval tasks. So far, these tasks have assumed a static document collection. In many practical scenarios, however, document collections are dynamic, where new documents are continuously added to the corpus. The ability to incrementally index new documents while preserving the ability to answer queries with both previously and newly indexed relevant documents is vital to applying GR models. In this paper, we address this practical continual learning problem for GR. We put forward a novel Continual-LEarner for generatiVE Retrieval (CLEVER) model and make two major contributions to continual learning for GR: (i) To encode new documents into docids with low computational cost, we present Incremental Product Quantization, which updates a partial quantization codebook according to two adaptive thresholds; and (ii) To memorize new documents for querying without forgetting previous knowledge, we propose a memory-augmented learning mechanism, to form meaningful connections between old and new documents. Empirical results demonstrate the effectiveness and efficiency of the proposed model.»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2306.15222)\]\[[7](http://arxiv.org/abs/2206.10128)\]\[[8](http://arxiv.org/abs/2310.12455)\]\[[9](http://arxiv.org/abs/2305.15115)\]\[[10](http://arxiv.org/abs/2409.18409)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data structures with a single large-scale neural network, offering the potential for improved efficiency and seamless integration with generative large language models. As an end-to-end paradigm, generative retrieval adopts a learned differentiable search index to conduct retrieval by directly generating document identifiers through corpus-specific constrained decoding. The generalization capabilities of generative retrieval on out-of-distribution corpora have gathered significant attention. In this paper, we examine the inherent limitations of constrained auto-regressive generation from two essential perspectives: constraints and beam search. We begin with the Bayes-optimal setting where the generative retrieval model exactly captures the underlying relevance distribution of all possible documents. Then we apply the model to specific corpora by simply adding corpus-specific constraints. Our main findings are two-fold: (i) For the effect of constraints, we derive a lower bound of the error, in terms of the KL divergence between the ground-truth and the model-predicted step-wise marginal distributions. (ii) For the beam search algorithm used during generation, we reveal that the usage of marginal distributions may not be an ideal approach. This paper aims to improve our theoretical understanding of the generalization capabilities of the auto-regressive decoding retrieval paradigm, laying a foundation for its limitations and inspiring future advancements toward more robust and generalizable generative retrieval.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2105.02274)\]\[[7](http://arxiv.org/abs/2206.10128)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
The category of continual learning in retrieval addresses the challenge of dynamically updating generative retrieval models in the face of evolving document collections \[[17](http://arxiv.org/abs/2308.14968)\]. Traditional generative retrieval (GR) models, which directly predict document identifiers using parametric models, have shown strong performance on ad-hoc retrieval tasks \[[17](http://arxiv.org/abs/2308.14968)\]. However, these models typically assume a static corpus, which limits their applicability in real-world scenarios where new documents are continuously added \[[17](http://arxiv.org/abs/2308.14968)\]. This limitation has motivated research into continual learning approaches that enable models to incrementally index new documents while maintaining the ability to retrieve both previously and newly indexed content \[[17](http://arxiv.org/abs/2308.14968)\]. One key contribution to this area is the development of Incremental Product Quantization, which allows for efficient encoding of new documents into docids by updating a partial quantization codebook based on adaptive thresholds \[[17](http://arxiv.org/abs/2308.14968)\]. Additionally, memory-augmented learning mechanisms have been proposed to prevent catastrophic forgetting, ensuring that new knowledge is integrated without compromising the model's ability to recall previously learned information \[[17](http://arxiv.org/abs/2308.14968)\]. These advancements are crucial for extending the practical utility of GR models in dynamic environments.
|    | reference                                                                                           |   date | key idea/summary                                                                                                                                                                                          |
|----|-----------------------------------------------------------------------------------------------------|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Continual Learning for Generative Retrieval over Dynamic Corpora](http://arxiv.org/abs/2308.14968) |    nan | The paper introduces CLEVER, a novel model for continual learning in generative retrieval, addressing the challenge of dynamically updating document collections while maintaining retrieval performance. |
### <a id='category-out-of-distribution-generalization'></a>Out-of-Distribution Generalization: 2 papers found.
Context: 
	Document 1: [Category]: «Out-of-Distribution Generalization»
[_citation_number]: «18»
[Snippet]: «Generative information retrieval methods retrieve documents by directly
generating their identifiers. Much effort has been devoted to developing
effective generative IR models. Less attention has been paid to the robustness
of these models. It is critical to assess the out-of-distribution (OOD)
generalization of generative IR models, i.e., how would such models generalize
to new distributions? To answer this question, we focus on OOD scenarios from
four perspectives in retrieval problems: (i)query variations; (ii)unseen query
types; (iii)unseen tasks; and (iv)corpus expansion. Based on this taxonomy, we
conduct empirical studies to analyze the OOD robustness of representative
generative IR models against dense retrieval models. Our empirical results
indicate that the OOD robustness of generative IR models is in need of
improvement. By inspecting the OOD robustness of generative IR models we aim to
contribute to the development of more reliable IR models. The code is available
at \url(https://github.com/Davion-Liu/GR_OOD).»

	Document 2: [Category]: «Out-of-Distribution Generalization»
[_citation_number]: «22»
[Snippet]: «Machine learning technologies have been used in a wide range of practical
systems. In practical situations, it is natural to expect the input-output
pairs of a machine learning model to satisfy some requirements. However, it is
difficult to obtain a model that satisfies requirements by just learning from
examples. A simple solution is to add a module that checks whether the
input-output pairs meet the requirements and then modifies the model's outputs.
Such a module, which we call a (\em concurrent verifier) (CV), can give a
certification, although how the generalizability of the machine learning model
changes using a CV is unclear. This paper gives a generalization analysis of
learning with a CV. We analyze how the learnability of a machine learning model
changes with a CV and show a condition where we can obtain a guaranteed
hypothesis using a verifier only in the inference time. We also show that
typical error bounds based on Rademacher complexity will be no larger than that
of the original model when using a CV in multi-class classification and
structured prediction settings.»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2306.15222)\]\[[7](http://arxiv.org/abs/2206.10128)\]\[[8](http://arxiv.org/abs/2310.12455)\]\[[9](http://arxiv.org/abs/2305.15115)\]\[[10](http://arxiv.org/abs/2409.18409)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2105.02274)\]\[[7](http://arxiv.org/abs/2206.10128)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Out-of-distribution (OOD) generalization has become a critical area of research in generative information retrieval, as models must perform reliably in real-world scenarios where data distributions shift \[[18](http://arxiv.org/abs/2412.18768)\]. Recent studies have identified four key OOD scenarios in retrieval tasks: query variations, unseen query types, unseen tasks, and corpus expansion \[[18](http://arxiv.org/abs/2412.18768)\]. These challenges highlight the limitations of current generative retrieval models, which often lack robustness when faced with distributional shifts \[[18](http://arxiv.org/abs/2412.18768)\]. Concurrently, researchers have explored methods to enhance model generalization, such as incorporating verification modules that ensure input-output consistency during inference \[[22](http://arxiv.org/abs/2210.05331)\]. These modules, known as concurrent verifiers (CV), aim to improve generalizability by modifying model outputs to meet specific requirements \[[22](http://arxiv.org/abs/2210.05331)\]. However, the impact of such modules on generalization remains an open question, particularly in complex tasks like multi-class classification and structured prediction \[[22](http://arxiv.org/abs/2210.05331)\]. The interplay between constraint design, decoding strategies, and generalization remains a focal point for improving the reliability of generative retrieval systems.
|    | reference                                                                                         |   date | key idea/summary                                                                                                                                                                                                                                                |
|----|---------------------------------------------------------------------------------------------------|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [On the Robustness of Generative Information Retrieval Models](http://arxiv.org/abs/2412.18768)   |    nan | The paper investigates the out-of-distribution robustness of generative information retrieval models, highlighting the need for improvement and providing empirical insights across four OOD scenarios.                                                         |
|  1 | [Generalization Analysis on Learning with a Concurrent Verifier](http://arxiv.org/abs/2210.05331) |    nan | This paper provides a generalization analysis of machine learning models using a concurrent verifier (CV), showing how the learnability changes and that error bounds based on Rademacher complexity are no larger than the original model in certain settings. |
### <a id='category-constrained-auto-regressive-generation'></a>Constrained Auto-Regressive Generation: 2 papers found.
Context: 
	Document 1: [Category]: «Constrained Auto-Regressive Generation»
[_citation_number]: «23»
[Snippet]: «As large language models (LLMs) are increasingly used across various
applications, there is a growing need to control text generation to satisfy
specific constraints or requirements. This raises a crucial question: Is it
possible to guarantee strict constraint satisfaction in generated outputs while
preserving the distribution of the original model as much as possible? We first
define the ideal distribution - the one closest to the original model, which
also always satisfies the expressed constraint - as the ultimate goal of
guaranteed generation. We then state a fundamental limitation, namely that it
is impossible to reach that goal through autoregressive training alone. This
motivates the necessity of combining training-time and inference-time methods
to enforce such guarantees. Based on this insight, we propose GUARD, a simple
yet effective approach that combines an autoregressive proposal distribution
with rejection sampling. Through GUARD's theoretical properties, we show how
controlling the KL divergence between a specific proposal and the target ideal
distribution simultaneously optimizes inference speed and distributional
closeness. To validate these theoretical concepts, we conduct extensive
experiments on two text generation settings with hard-to-satisfy constraints: a
lexical constraint scenario and a sentiment reversal scenario. These
experiments show that GUARD achieves perfect constraint satisfaction while
almost preserving the ideal distribution with highly improved inference
efficiency. GUARD provides a principled approach to enforcing strict guarantees
for LLMs without compromising their generative capabilities.»

	Document 2: [Category]: «Constrained Auto-Regressive Generation»
[_citation_number]: «24»
[Snippet]: «Despite the success of autoregressive large language models in text
generation, it remains a major challenge to generate text that satisfies
complex constraints: sampling from the conditional distribution
$(\Pr)(\text(text) | \alpha)$ is intractable for even the simplest lexical
constraints $\alpha$. To overcome this challenge, we propose to use tractable
probabilistic models (TPMs) to impose lexical constraints in autoregressive
text generation models, which we refer to as GeLaTo (Generating Language with
Tractable Constraints). To demonstrate the effectiveness of this framework, we
use distilled hidden Markov models, where we can efficiently compute
$(\Pr)(\text(text) | \alpha)$, to guide autoregressive generation from GPT2.
GeLaTo achieves state-of-the-art performance on challenging benchmarks for
constrained text generation (e.g., CommonGen), beating various strong baselines
by a large margin. Our work not only opens up new avenues for controlling large
language models but also motivates the development of more expressive TPMs.»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2306.15222)\]\[[7](http://arxiv.org/abs/2206.10128)\]\[[8](http://arxiv.org/abs/2310.12455)\]\[[9](http://arxiv.org/abs/2305.15115)\]\[[10](http://arxiv.org/abs/2409.18409)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data structures with a single large-scale neural network, offering the potential for improved efficiency and seamless integration with generative large language models. As an end-to-end paradigm, generative retrieval adopts a learned differentiable search index to conduct retrieval by directly generating document identifiers through corpus-specific constrained decoding. The generalization capabilities of generative retrieval on out-of-distribution corpora have gathered significant attention.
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2105.02274)\]\[[7](http://arxiv.org/abs/2206.10128)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
Constrained auto-regressive generation has emerged as a critical area of research, particularly in the context of large language models (LLMs), where the need to satisfy specific constraints while preserving the original model's distribution is paramount \[[23](http://arxiv.org/abs/2410.06716)\]. This challenge is compounded by the intractability of sampling from conditional distributions under complex constraints, such as lexical or sentiment-based requirements \[[24](http://arxiv.org/abs/2304.07438)\]. Researchers have proposed various approaches to address these limitations, including the use of tractable probabilistic models (TPMs) to guide generation, as seen in frameworks like GeLaTo, which leverages distilled hidden Markov models to efficiently compute constrained probabilities \[[24](http://arxiv.org/abs/2304.07438)\]. Additionally, methods such as GUARD have been introduced, combining autoregressive proposal distributions with rejection sampling to achieve both constraint satisfaction and distributional fidelity \[[23](http://arxiv.org/abs/2410.06716)\]. These approaches highlight the importance of balancing inference efficiency with the accuracy of generated outputs, especially when dealing with hard-to-satisfy constraints. The theoretical underpinnings of these methods, such as the role of KL divergence in optimizing distributional closeness, further underscore the complexity of ensuring strict guarantees in auto-regressive generation \[[23](http://arxiv.org/abs/2410.06716)\]. Overall, these studies provide foundational insights into the challenges and potential solutions for constrained generation, setting the stage for more robust and generalizable methods in the field.
|    | reference                                                                                   |   date | key idea/summary                                                                                                                                                                                                                                 |
|----|---------------------------------------------------------------------------------------------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Guaranteed Generation from Large Language Models](http://arxiv.org/abs/2410.06716)         |    nan | GUARD is a method that combines autoregressive proposal distribution with rejection sampling to enforce strict constraint satisfaction in text generation while preserving the original model's distribution and improving inference efficiency. |
|  1 | [Tractable Control for Autoregressive Language Generation](http://arxiv.org/abs/2304.07438) |    nan | GeLaTo is a framework that uses tractable probabilistic models to impose lexical constraints in autoregressive text generation, achieving state-of-the-art performance on constrained text generation tasks.                                     |
### <a id='category-beam-search-in-retrieval'></a>Beam Search in Retrieval: 1 papers found.
Context: 
	Document 1: [Category]: «Beam Search in Retrieval»
[_citation_number]: «26»
[Snippet]: «Retrieving relevant targets from an extremely large target set under computational limits is a common challenge for information retrieval and recommendation systems. Tree models, which formulate targets as leaves of a tree with trainable node-wise scorers, have attracted a lot of interests in tackling this challenge due to their logarithmic computational complexity in both training and testing. Tree-based deep models (TDMs) and probabilistic label trees (PLTs) are two representative kinds of them. Though achieving many practical successes, existing tree models suffer from the training-testing discrepancy, where the retrieval performance deterioration caused by beam search in testing is not considered in training. This leads to an intrinsic gap between the most relevant targets and those retrieved by beam search with even the optimally trained node-wise scorers. We take a first step towards understanding and analyzing this problem theoretically, and develop the concept of Bayes optimality under beam search and calibration under beam search as general analyzing tools for this purpose. Moreover, to eliminate the discrepancy, we propose a novel algorithm for learning optimal tree models under beam search. Experiments on both synthetic and real data verify the rationality of our theoretical analysis and demonstrate the superiority of our algorithm compared to state-of-the-art methods.»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-14T06:54:49+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2010.00904)\]. Further details \[[6](http://arxiv.org/abs/2306.15222)\]\[[7](http://arxiv.org/abs/2206.10128)\]\[[8](http://arxiv.org/abs/2310.12455)\]\[[9](http://arxiv.org/abs/2305.15115)\]\[[10](http://arxiv.org/abs/2409.18409)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Generative retrieval seeks to replace traditional search index data structures with a single large-scale neural network, offering the potential for improved efficiency and seamless integration with generative large language models. As an end-to-end paradigm, generative retrieval adopts a learned differentiable search index to conduct retrieval by directly generating document identifiers through corpus-specific constrained decoding. The generalization capabilities of generative retrieval on out-of-distribution corpora have gathered significant attention. In this paper, we examine the inherent limitations of constrained auto-regressive generation from two essential perspectives: constraints and beam search. We begin with the Bayes-optimal setting where the generative retrieval model exactly captures the underlying relevance distribution of all possible documents. Then we apply the model to specific corpora by simply adding corpus-specific constraints. Our main findings are two-fold: (i) For the effect of constraints, we derive a lower bound of the error, in terms of the KL divergence between the ground-truth and the model-predicted step-wise marginal distributions. (ii) For the beam search algorithm used during generation, we reveal that the usage of marginal distributions may not be an ideal approach. This paper aims to improve our theoretical understanding of the generalization capabilities of the auto-regressive decoding retrieval paradigm, laying a foundation for its limitations and inspiring future advancements toward more robust and generalizable generative retrieval.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2010.00904)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2105.02274)\]\[[7](http://arxiv.org/abs/2206.10128)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer:  
Beam search in retrieval has been a focal point in information retrieval and recommendation systems, particularly in scenarios involving large target sets and computational constraints \[[26](http://arxiv.org/abs/2006.15408)\]. Tree-based models, such as Tree-based Deep Models (TDMs) and Probabilistic Label Trees (PLTs), have gained traction due to their logarithmic computational complexity, enabling efficient training and testing \[[26](http://arxiv.org/abs/2006.15408)\]. However, these models face challenges in aligning training and testing performance, particularly due to the training-testing discrepancy caused by beam search during inference \[[26](http://arxiv.org/abs/2006.15408)\]. This discrepancy leads to a gap between the most relevant targets and those retrieved using beam search, even with optimally trained node-wise scorers \[[26](http://arxiv.org/abs/2006.15408)\]. To address this, researchers have introduced concepts like Bayes optimality under beam search and calibration under beam search, offering theoretical frameworks to analyze and improve retrieval performance \[[26](http://arxiv.org/abs/2006.15408)\]. Additionally, novel algorithms have been proposed to learn optimal tree models under beam search, demonstrating superior performance on both synthetic and real-world data \[[26](http://arxiv.org/abs/2006.15408)\]. These advancements highlight the importance of addressing beam search limitations to enhance the effectiveness of tree-based retrieval systems.
|    | reference                                                                         |   date | key idea/summary                                                                                                                                                                                                 |
|----|-----------------------------------------------------------------------------------|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Learning Optimal Tree Models Under Beam Search](http://arxiv.org/abs/2006.15408) |    nan | The paper addresses the training-testing discrepancy in tree-based models by introducing Bayes optimality under beam search and proposes a novel algorithm to eliminate this gap, validated through experiments. |
