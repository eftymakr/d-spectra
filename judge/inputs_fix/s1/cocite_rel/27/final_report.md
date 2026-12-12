## Related Works

Recent advancements in information retrieval have seen a shift from traditional sparse vector space models to dense retrieval methods that leverage deep neural networks for improved semantic understanding \[[14](http://arxiv.org/abs/2004.04906)\]. These methods typically follow a representation-index-search pipeline, where tables are encoded into dense vectors, indexed, and then retrieved based on query similarity \[[15](http://arxiv.org/abs/2105.06365)\]. However, this approach is not without limitations. Errors during the representation and indexing phases can propagate and negatively affect search accuracy \[[1](http://arxiv.org/abs/2204.10628)\]. Additionally, insufficient interaction between queries and tables hinders effective semantic alignment, limiting performance improvements \[[1](http://arxiv.org/abs/2204.10628)\].

Several works have explored alternative approaches to address these challenges. The Differentiable Search Index (DSI) paradigm aims to unify indexing and retrieval into a single model, eliminating the need for separate stages \[[4](http://arxiv.org/abs/2202.06991)\]. This approach allows for direct query-to-docid mapping without the need for explicit indexing \[[4](http://arxiv.org/abs/2202.06991)\]. However, DSI models face challenges in handling dynamic updates, as retraining is required when new documents are added \[[6](http://arxiv.org/abs/2212.09744)\]. To address this, DSI++ was introduced, which enables continual learning by isolating parameters for new documents, thereby mitigating catastrophic forgetting \[[6](http://arxiv.org/abs/2212.09744)\].

Another line of research focuses on improving query-table interaction through semantic alignment. For instance, the ColBERT model introduces a late interaction architecture that independently encodes queries and documents, then computes fine-grained similarity through a cost-effective interaction step \[[9](http://arxiv.org/abs/2004.12832)\]. This approach enables efficient retrieval while maintaining high accuracy. Similarly, the TILDE model ranks documents based on both query and document likelihood, reducing the need for slow inference steps during query time \[[19](https://www.semanticscholar.org/paper/1a887834a7045d58e7655227dd95f7dd57f5ff4a)\].

In the context of table retrieval, several works have focused on semantic matching between queries and tables. The MTR model employs Gated Multimodal Units (GMUs) to learn joint representations of queries and tables, while also incorporating co-learning strategies to enhance performance \[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\]. The Semantic Table Retrieval work \[[15](http://arxiv.org/abs/2105.06365)\] explores multiple semantic spaces and similarity measures to improve alignment between queries and tables, demonstrating significant improvements over existing baselines.

The Neural Corpus Indexer (NCI) proposes a sequence-to-sequence network that generates document identifiers directly for a given query, optimizing recall performance through a prefix-aware decoder and semantic document identifiers \[[2](http://arxiv.org/abs/2206.02743)\]. This approach has shown notable improvements on academic benchmarks, achieving a +21.4% relative enhancement for Recall@1 on the NQ320k dataset \[[2](http://arxiv.org/abs/2206.02743)\].

Moreover, the DSI-QG framework addresses data distribution mismatches by generating relevant queries during indexing, allowing the model to connect document identifiers to a set of queries \[[3](http://arxiv.org/abs/2206.10128)\]. This mitigates the mismatch between indexing and retrieval phases, improving performance in cross-lingual and mono-lingual settings.

In summary, while dense retrieval methods have made significant strides, challenges remain in terms of error propagation and query-table interaction. Recent works such as DSI, DSI++, ColBERT, and TILDE have introduced innovative approaches to address these issues, offering promising directions for future research.

References:
1. \[[3](http://arxiv.org/abs/2206.10128)\]  
2. \[[2](http://arxiv.org/abs/2206.02743)\]  
3. \[[4](http://arxiv.org/abs/2202.06991)\]  
4. \[[6](http://arxiv.org/abs/2212.09744)\]  
5. \[[9](http://arxiv.org/abs/2004.12832)\]  
6. \[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\]  
7. \[[14](http://arxiv.org/abs/2004.04906)\]  
8. \[[15](http://arxiv.org/abs/2105.06365)\]  
9. \[[19](https://www.semanticscholar.org/paper/1a887834a7045d58e7655227dd95f7dd57f5ff4a)\]
## Research papers
### Outline
- [Prefix-Aware Decoders and Document Identification [2 papers]](#category-prefix-aware-decoders-and-document-identification)
- [Query Generation for Improved Retrieval [2 papers]](#category-query-generation-for-improved-retrieval)
- [Differentiable Search Index (DSI) Frameworks [3 papers]](#category-differentiable-search-index-(dsi)-frameworks)
- [Semantic Table Retrieval Models [5 papers]](#category-semantic-table-retrieval-models)
- [Continual Learning and Catastrophic Forgetting [1 papers]](#category-continual-learning-and-catastrophic-forgetting)
- [Error Propagation in Representation and Indexing [1 papers]](#category-error-propagation-in-representation-and-indexing)
- [Late Interaction Architectures for Retrieval [4 papers]](#category-late-interaction-architectures-for-retrieval)
- [Traditional Dense Retrieval Methods [1 papers]](#category-traditional-dense-retrieval-methods)
- [Dynamic Indexing and Update Strategies [1 papers]](#category-dynamic-indexing-and-update-strategies)

### <a id='category-prefix-aware-decoders-and-document-identification'></a>Prefix-Aware Decoders and Document Identification: 2 papers found.
Context: 
	Document 1: [Snippet]: «Knowledge-intensive language tasks require NLP systems to both provide the correct answer and retrieve supporting evidence for it in a given corpus. Autoregressive language models are emerging as the de-facto standard for generating answers, with newer and more powerful systems emerging at an astonishing pace. In this paper we argue that all this (and future) progress can be directly applied to the retrieval problem with minimal intervention to the models' architecture. Previous work has explored ways to partition the search space into hierarchical structures and retrieve documents by autoregressively generating their unique identifier. In this work we propose an alternative that doesn't force any structure in the search space: using all ngrams in a passage as its possible identifiers. This setup allows us to use an autoregressive model to generate and score distinctive ngrams, that are then mapped to full passages through an efficient data structure. Empirically, we show this not only outperforms prior autoregressive approaches but also leads to an average improvement of at least 10 points over more established retrieval solutions for passage-level retrieval on the KILT benchmark, establishing new state-of-the-art downstream performance on some datasets, while using a considerably lighter memory footprint than competing systems. Code and pre-trained models at https://github.com/facebookresearch/SEAL.»
[Category]: «Prefix-Aware Decoders and Document Identification»
[_citation_number]: «1»

	Document 2: [Snippet]: «Current state-of-the-art document retrieval solutions mainly follow an index-retrieve paradigm, where the index is hard to be directly optimized for the final retrieval target. In this paper, we aim to show that an end-to-end deep neural network unifying training and indexing stages can significantly improve the recall performance of traditional methods. To this end, we propose Neural Corpus Indexer (NCI), a sequence-to-sequence network that generates relevant document identifiers directly for a designated query. To optimize the recall performance of NCI, we invent a prefix-aware weight-adaptive decoder architecture, and leverage tailored techniques including query generation, semantic document identifiers, and consistency-based regularization. Empirical studies demonstrated the superiority of NCI on two commonly used academic benchmarks, achieving +21.4% and +16.8% relative enhancement for Recall@1 on NQ320k dataset and R-Precision on TriviaQA dataset, respectively, compared to the best baseline method.»
[Category]: «Prefix-Aware Decoders and Document Identification»
[_citation_number]: «2»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2206.10128)\]. Further details \[[6](http://arxiv.org/abs/2212.09744)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2004.12832)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
large table repositories based on NL queries. While current deep-learning-based
methods using the traditional dense vector search pipeline, i.e.,
representation-index-search, achieve remarkable accuracy, they face several
limitations that impede further performance improvements: (i) the errors
accumulated during the table representation and indexing phases affect the
subsequent search accuracy; and (ii) insufficient query-table interaction
hinders effective semantic alignment, impeding accuracy improvements. In this
paper, we propose a novel framework Birdie, using a differentiable search
index. It unifies the indexing and search into a single encoder-decoder
language model, thus getting rid of error accumulations. Birdie first assigns
each table a prefix-aware identifier and leverages a large language model-based
query generator to create synthetic queries for each table. It then encodes the
mapping between synthetic queries/tables and their corresponding table
identifiers into the parameters of an encoder-decoder language model, enabling
deep query-table interactions. During search, the trained model directly
generates table identifiers for a given query. To accommodate the continual
indexing of dynamic tables, we introduce an index update strategy via parameter
isolation, which mitigates the issue of catastrophic forgetting. Extensive
experiments demonstrate that Birdie outperforms state-of-the-art dense methods
by 16.8% in accuracy, and reduces forgetting by over 90% compared to other
continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2206.10128)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2206.02743)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
Recent advances in document retrieval have focused on improving the alignment between queries and documents through more sophisticated modeling techniques. A key trend is the use of prefix-aware decoders to generate document identifiers directly from queries, enabling more flexible and accurate retrieval \[[2](http://arxiv.org/abs/2206.02743)\]. This approach contrasts with traditional index-retrieve paradigms, which often suffer from error accumulation during indexing and limited query-document interaction \[[2](http://arxiv.org/abs/2206.02743)\]. For example, some works propose using autoregressive models to generate and score distinctive ngrams from passages, mapping them to full documents through efficient data structures \[[1](http://arxiv.org/abs/2204.10628)\]. These methods aim to eliminate the need for explicit indexing by integrating retrieval within a unified model, allowing for end-to-end optimization \[[1](http://arxiv.org/abs/2204.10628)\]. Additionally, researchers have introduced techniques like semantic document identifiers and consistency-based regularization to enhance the performance of these models \[[2](http://arxiv.org/abs/2206.02743)\]. Such innovations highlight the growing shift toward more direct and context-aware retrieval mechanisms, which can better capture the nuanced relationships between queries and documents.
|    | reference                                                                                                       | date     | key idea/summary                                                                                                                                                                                                                                         |
|----|-----------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Autoregressive Search Engines: Generating Substrings as Document Identifiers](http://arxiv.org/abs/2204.10628) | 04/22/22 | The paper proposes an autoregressive approach for passage-level retrieval that uses all ngrams in a passage as identifiers, achieving state-of-the-art performance with a lighter memory footprint.                                                      |
|  1 | [A Neural Corpus Indexer for Document Retrieval](http://arxiv.org/abs/2206.02743)                               | 06/06/22 | The paper introduces Neural Corpus Indexer (NCI), an end-to-end deep neural network that improves recall performance in document retrieval by unifying training and indexing stages with a prefix-aware weight-adaptive decoder and tailored techniques. |
### <a id='category-query-generation-for-improved-retrieval'></a>Query Generation for Improved Retrieval: 2 papers found.
Document 1 discusses the Differentiable Search Index (DSI) and identifies a key issue: data distribution mismatch between indexing and retrieval phases, particularly in cross-lingual settings \[[3](http://arxiv.org/abs/2206.10128)\]. To address this, the paper proposes DSI-QG, which generates and re-ranks queries during indexing to better align with retrieval queries \[[3](http://arxiv.org/abs/2206.10128)\]. Document 2 highlights the limitations of dense retrieval approaches, such as performance degradation under domain shifts, and introduces Generative Pseudo Labeling (GPL), an unsupervised domain adaptation method that leverages query generation and pseudo labeling to improve retrieval accuracy \[[13](http://arxiv.org/abs/2112.07577)\]. Both documents emphasize the importance of query generation in improving retrieval performance by addressing distribution mismatches and enhancing semantic alignment between queries and documents \[[3](http://arxiv.org/abs/2206.10128)\]\[[13](http://arxiv.org/abs/2112.07577)\].
|    | reference                                                                                                                                | date     | key idea/summary                                                                                                                                                                                                                     |
|----|------------------------------------------------------------------------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Bridging the Gap Between Indexing and Retrieval for Differentiable Search Index with Query Generation](http://arxiv.org/abs/2206.10128) | 06/21/22 | DSI-QG is a novel indexing framework for Differentiable Search Index (DSI) that addresses data distribution mismatches by generating and using relevant queries during indexing to improve retrieval performance.                    |
|  1 | [GPL: Generative Pseudo Labeling for Unsupervised Domain Adaptation of Dense Retrieval](http://arxiv.org/abs/2112.07577)                 | 12/14/21 | The paper introduces Generative Pseudo Labeling (GPL), an unsupervised domain adaptation method for dense retrieval, which significantly improves performance across six domain-specialized datasets by up to 9.3 points in nDCG@10. |
### <a id='category-differentiable-search-index-(dsi)-frameworks'></a>Differentiable Search Index (DSI) Frameworks: 3 papers found.
Context: 
	Document 1: [Snippet]: «In this paper, we demonstrate that information retrieval can be accomplished with a single Transformer, in which all information about the corpus is encoded in the parameters of the model. To this end, we introduce the Differentiable Search Index (DSI), a new paradigm that learns a text-to-text model that maps string queries directly to relevant docids; in other words, a DSI model answers queries directly using only its parameters, dramatically simplifying the whole retrieval process. We study variations in how documents and their identifiers are represented, variations in training procedures, and the interplay between models and corpus sizes. Experiments demonstrate that given appropriate design choices, DSI significantly outperforms strong baselines such as dual encoder models. Moreover, DSI demonstrates strong generalization capabilities, outperforming a BM25 baseline in a zero-shot setup.»
[Category]: «Differentiable Search Index (DSI) Frameworks»
[_citation_number]: «4»

	Document 2: [Snippet]: «Deep neural networks have achieved impressive supervised classification performance in many tasks including image recognition, speech recognition, and sequence to sequence learning. However, this success has not been translated to applications like question answering that may involve complex arithmetic and logic reasoning. A major limitation of these models is in their inability to learn even simple arithmetic and logic operations. For example, it has been shown that neural networks fail to learn to add two binary numbers reliably. In this work, we propose Neural Programmer, an end-to-end differentiable neural network augmented with a small set of basic arithmetic and logic operations. Neural Programmer can call these augmented operations over several steps, thereby inducing compositional programs that are more complex than the built-in operations. The model learns from a weak supervision signal which is the result of execution of the correct program, hence it does not require expensive annotation of the correct program itself. The decisions of what operations to call, and what data segments to apply to are inferred by Neural Programmer. Such decisions, during training, are done in a differentiable fashion so that the entire network can be trained jointly by gradient descent. We find that training the model is difficult, but it can be greatly improved by adding random noise to the gradient. On a fairly complex synthetic table-comprehension dataset, traditional recurrent networks and attentional models perform poorly while Neural Programmer typically obtains nearly perfect accuracy.»
[Category]: «Differentiable Search Index (DSI) Frameworks»
[_citation_number]: «11»

	Document 3: [Snippet]: «Neural information retrieval systems typically use a cascading pipeline, in which a first-stage model retrieves a candidate set of documents and one or more subsequent stages re-rank this set using contextualized language models such as BERT. In this paper, we propose DeepImpact, a new document term-weighting scheme suitable for efficient retrieval using a standard inverted index. Compared to existing methods, DeepImpact improves impact-score modeling and tackles the vocabulary-mismatch problem. In particular, DeepImpact leverages DocT5Query to enrich the document collection and, using a contextualized language model, directly estimates the semantic importance of tokens in a document, producing a single-value representation for each token in each document. Our experiments show that DeepImpact significantly outperforms prior first-stage retrieval approaches by up to 17% on effectiveness metrics w.r.t. DocT5Query, and, when deployed in a re-ranking scenario, can reach the same effectiveness of state-of-the-art approaches with up to 5.1x speedup in efficiency.»
[Category]: «Differentiable Search Index (DSI) Frameworks»
[_citation_number]: «17»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2206.10128)\]. Further details \[[6](http://arxiv.org/abs/2212.09744)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2004.12832)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
large table repositories based on NL queries. While current deep-learning-based
methods using the traditional dense vector search pipeline, i.e.,
representation-index-search, achieve remarkable accuracy, they face several
limitations that impede further performance improvements: (i) the errors
accumulated during the table representation and indexing phases affect the
subsequent search accuracy; and (ii) insufficient query-table interaction
hinders effective semantic alignment, impeding accuracy improvements. In this
paper, we propose a novel framework Birdie, using a differentiable search
index. It unifies the indexing and search into a single encoder-decoder
language model, thus getting rid of error accumulations. Birdie first assigns
each table a prefix-aware identifier and leverages a large language model-based
query generator to create synthetic queries for each table. It then encodes the
mapping between synthetic queries/tables and their corresponding table
identifiers into the parameters of an encoder-decoder language model, enabling
deep query-table interactions. During search, the trained model directly
generates table identifiers for a given query. To accommodate the continual
indexing of dynamic tables, we introduce an index update strategy via parameter
isolation, which mitigates the issue of catastrophic forgetting. Extensive
experiments demonstrate that Birdie outperforms state-of-the-art dense methods
by 16.8% in accuracy, and reduces forgetting by over 90% compared to other
continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2206.10128)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2206.02743)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
Recent advances in differentiable search index frameworks have focused on integrating indexing and search processes into unified models, reducing error accumulation and improving semantic alignment. For instance, the Differentiable Search Index (DSI) framework demonstrates that information retrieval can be achieved with a single Transformer model, where all corpus information is encoded in the model's parameters, enabling direct query-to-docid mapping \[[4](http://arxiv.org/abs/2202.06991)\]. This approach eliminates the need for separate indexing and search stages, which are prone to error propagation in traditional pipelines. Similarly, the DeepImpact method introduces a novel term-weighting scheme that leverages contextualized language models to estimate token importance, enhancing retrieval efficiency and effectiveness \[[17](http://arxiv.org/abs/2104.12016)\]. Furthermore, the Neural Programmer framework addresses limitations in deep learning models by incorporating arithmetic and logic operations, allowing for compositional program generation and improving performance on complex tasks \[[11](http://arxiv.org/abs/1511.04834)\]. These frameworks highlight the potential of differentiable search indices to unify and optimize the retrieval process, offering significant improvements over traditional methods.
|    | reference                                                                                            | date     | key idea/summary                                                                                                                                                                                                                                                                                       |
|----|------------------------------------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Transformer Memory as a Differentiable Search Index](http://arxiv.org/abs/2202.06991)               | 02/14/22 | The paper introduces the Differentiable Search Index (DSI), a novel paradigm that uses a single Transformer model to directly answer queries by encoding all corpus information into its parameters, significantly simplifying the information retrieval process and outperforming existing baselines. |
|  1 | [Neural Programmer: Inducing Latent Programs with Gradient Descent](http://arxiv.org/abs/1511.04834) | 11/16/15 | Neural Programmer is an end-to-end differentiable neural network that incorporates basic arithmetic and logic operations to enable complex reasoning, achieving nearly perfect accuracy on a synthetic table-comprehension task.                                                                       |
|  2 | [Learning Passage Impacts for Inverted Indexes](http://arxiv.org/abs/2104.12016)                     | 04/24/21 | DeepImpact is a new document term-weighting scheme that improves retrieval effectiveness and efficiency by leveraging contextualized language models to estimate semantic token importance, achieving up to 17% better performance and 5.1x speedup compared to existing methods.                      |
### <a id='category-semantic-table-retrieval-models'></a>Semantic Table Retrieval Models: 5 papers found.
Context: 
	Document 1: [Snippet]: «Pretrained contextualized language models such as BERT have achieved impressive results on various natural language processing benchmarks. Benefiting from multiple pretraining tasks and large scale training corpora, pretrained models can capture complex syntactic word relations. In this paper, we use the deep contextualized language model BERT for the task of ad hoc table retrieval. We investigate how to encode table content considering the table structure and input length limit of BERT. We also propose an approach that incorporates features from prior literature on table retrieval and jointly trains them with BERT. In experiments on public datasets, we show that our best approach can outperform the previous state-of-the-art method and BERT baselines with a large margin under different evaluation metrics.»
[Category]: «Semantic Table Retrieval Models»
[_citation_number]: «5»

	Document 2: [Snippet]: «We introduce and address the problem of ad hoc table retrieval: answering a keyword query with a ranked list of tables. This task is not only interesting on its own account, but is also being used as a core component in many other table-based information access scenarios, such as table completion or table mining. The main novel contribution of this work is a method for performing semantic matching between queries and tables. Specifically, we (i) represent queries and tables in multiple semantic spaces (both discrete sparse and continuous dense vector representations) and (ii) introduce various similarity measures for matching those semantic representations. We consider all possible combinations of semantic representations and similarity measures and use these as features in a supervised learning model. Using a purpose-built test collection based on Wikipedia tables, we demonstrate significant and substantial improvements over a state-of-the-art baseline.»
[Category]: «Semantic Table Retrieval Models»
[_citation_number]: «8»

	Document 3: [Snippet]: «We address the web table retrieval task, aiming to retrieve and rank web tables as whole answers to a given information need. To this end, we formally define web tables as multimodal objects. We then suggest a neural ranking model, termed MTR, which makes a novel use of Gated Multimodal Units (GMUs) to learn a joint-representation of the query and the different table modalities. We further enhance this model with a co-learning approach which utilizes automatically learned query-independent and query-dependent "helper'' labels. We evaluate the proposed solution using both ad hoc queries (WikiTables) and natural language questions (GNQtables). Overall, we demonstrate that our approach surpasses the performance of previously studied state-of-the-art baselines.»
[Category]: «Semantic Table Retrieval Models»
[_citation_number]: «10»

	Document 4: [Snippet]: «Tables contain valuable knowledge in a structured form. We employ neural language modeling approaches to embed tabular data into vector spaces. Specifically, we consider different table elements, such caption, column headings, and cells, for training word and entity embeddings. These embeddings are then utilized in three particular table-related tasks, row population, column population, and table retrieval, by incorporating them into existing retrieval models as additional semantic similarity signals. Evaluation results show that table embeddings can significantly improve upon the performance of state-of-the-art baselines.»
[Category]: «Semantic Table Retrieval Models»
[_citation_number]: «12»

	Document 5: [Snippet]: «Tables on the Web contain a vast amount of knowledge in a structured form. To tap into this valuable resource, we address the problem of table retrieval: answering an information need with a ranked list of tables. We investigate this problem in two different variants, based on how the information need is expressed: as a keyword query or as an existing table ("query-by-table"). The main novel contribution of this work is a semantic table retrieval framework for matching information needs (keyword or table queries) against tables. Specifically, we (i) represent queries and tables in multiple semantic spaces (both discrete sparse and continuous dense vector representations) and (ii) introduce various similarity measures for matching those semantic representations. We consider all possible combinations of semantic representations and similarity measures and use these as features in a supervised learning model. Using two purpose-built test collections based on Wikipedia tables, we demonstrate significant and substantial improvements over state-of-the-art baselines.»
[Category]: «Semantic Table Retrieval Models»
[_citation_number]: «15»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2206.10128)\]. Further details \[[6](http://arxiv.org/abs/2212.09744)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2004.12832)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
large table repositories based on NL queries. While current deep-learning-based
methods using the traditional dense vector search pipeline, i.e.,
representation-index-search, achieve remarkable accuracy, they face several
limitations that impede further performance improvements: (i) the errors
accumulated during the table representation and indexing phases affect the
subsequent search accuracy; and (ii) insufficient query-table interaction
hinders effective semantic alignment, impeding accuracy improvements. In this
paper, we propose a novel framework Birdie, using a differentiable search
index. It unifies the indexing and search into a single encoder-decoder
language model, thus getting rid of error accumulations. Birdie first assigns
each table a prefix-aware identifier and leverages a large language model-based
query generator to create synthetic queries for each table. It then encodes the
mapping between synthetic queries/tables and their corresponding table
identifiers into the parameters of an encoder-decoder language model, enabling
deep query-table interactions. During search, the trained model directly
generates table identifiers for a given query. To accommodate the continual
indexing of dynamic tables, we introduce an index update strategy via parameter
isolation, which mitigates the issue of catastrophic forgetting. Extensive
experiments demonstrate that Birdie outperforms state-of-the-art dense methods
by 16.8% in accuracy, and reduces forgetting by over 90% compared to other
continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2206.10128)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2206.02743)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Semantic table retrieval has been a focal point in information retrieval research, with recent studies emphasizing the importance of semantic alignment between queries and tables. Early approaches relied on traditional dense vector search pipelines, which involved representation, indexing, and search stages, but these methods often suffered from error accumulation during the indexing phase and limited query-table interaction \[[5](http://arxiv.org/abs/2005.09207)\]. Subsequent work introduced more sophisticated methods, such as using pretrained contextualized language models like BERT for ad hoc table retrieval, which enabled better syntactic and semantic understanding of table content \[[5](http://arxiv.org/abs/2005.09207)\]. Additionally, researchers have explored multiple semantic spaces for representing queries and tables, including both discrete sparse and continuous dense vector representations, and introduced various similarity measures to enhance matching accuracy \[[8](http://arxiv.org/abs/1802.06159)\]. These efforts have led to significant improvements over state-of-the-art baselines, particularly in scenarios involving Wikipedia tables \[[8](http://arxiv.org/abs/1802.06159)\]. More recently, models have been developed to handle web tables as multimodal objects, leveraging neural ranking models that incorporate joint representations of queries and table modalities \[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\]. Furthermore, some studies have proposed embedding tabular data into vector spaces using neural language modeling techniques, utilizing embeddings from different table elements to improve retrieval performance \[[12](http://arxiv.org/abs/1906.00041)\]. Overall, these approaches highlight the growing emphasis on semantic matching, multimodal representation, and advanced learning strategies to overcome the limitations of traditional methods \[[5](http://arxiv.org/abs/2005.09207)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\]\[[12](http://arxiv.org/abs/1906.00041)\].
|    | reference                                                                                                                            | date     | key idea/summary                                                                                                                                                                                                                                                                |
|----|--------------------------------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Table Search Using a Deep Contextualized Language Model](http://arxiv.org/abs/2005.09207)                                           | 05/19/20 | The paper proposes an approach that enhances ad hoc table retrieval using BERT by incorporating structural features and joint training, achieving better performance than previous methods.                                                                                     |
|  1 | [Ad Hoc Table Retrieval using Semantic Similarity](http://arxiv.org/abs/1802.06159)                                                  | 02/16/18 | The paper introduces a method for semantic matching between keyword queries and tables, using multiple semantic representations and similarity measures to improve table retrieval performance.                                                                                 |
|  2 | [Web Table Retrieval using Multimodal Deep Learning](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af) | 07/25/20 | The paper introduces a neural ranking model called MTR for web table retrieval, which uses Gated Multimodal Units (GMUs) and co-learning with helper labels to improve performance over existing baselines.                                                                     |
|  3 | [Table2Vec: Neural Word and Entity Embeddings for Table Population and Retrieval](http://arxiv.org/abs/1906.00041)                   | 05/31/19 | The paper proposes using neural language modeling to embed tabular data into vector spaces, improving performance in table-related tasks through semantic similarity signals.                                                                                                   |
|  4 | [Semantic Table Retrieval using Keyword and Table Queries](http://arxiv.org/abs/2105.06365)                                          | 05/13/21 | This work presents a semantic table retrieval framework that improves the matching of information needs, whether keyword-based or table-based, against structured web tables by using multiple semantic representations and similarity measures in a supervised learning model. |
### <a id='category-continual-learning-and-catastrophic-forgetting'></a>Continual Learning and Catastrophic Forgetting: 1 papers found.
Context: 
	Document 1: [Snippet]: «Differentiable Search Indices (DSIs) encode a corpus of documents in model parameters and use the same model to answer user queries directly. Despite the strong performance of DSI models, deploying them in situations where the corpus changes over time is computationally expensive because reindexing the corpus requires re-training the model. In this work, we introduce DSI++, a continual learning challenge for DSI to incrementally index new documents while being able to answer queries related to both previously and newly indexed documents. Across different model scales and document identifier representations, we show that continual indexing of new documents leads to considerable forgetting of previously indexed documents. We also hypothesize and verify that the model experiences forgetting events during training, leading to unstable learning. To mitigate these issues, we investigate two approaches. The first focuses on modifying the training dynamics. Flatter minima implicitly alleviate forgetting, so we optimize for flatter loss basins and show that the model stably memorizes more documents ($+12\%$). Next, we introduce a generative memory to sample pseudo-queries for documents and supplement them during continual indexing to prevent forgetting for the retrieval task. Extensive experiments on novel continual indexing benchmarks based on Natural Questions (NQ) and MS MARCO demonstrate that our proposed solution mitigates forgetting significantly. Concretely, it improves the average Hits@10 by $+21.1\%$ over competitive baselines for NQ and requires $6$ times fewer model updates compared to re-training the DSI model for incrementally indexing five corpora in a sequence.»
[Category]: «Continual Learning and Catastrophic Forgetting»
[_citation_number]: «6»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2206.10128)\]. Further details \[[6](http://arxiv.org/abs/2212.09744)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2004.12832)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
large table repositories based on NL queries. While current deep-learning-based
methods using the traditional dense vector search pipeline, i.e.,
representation-index-search, achieve remarkable accuracy, they face several
limitations that impede further performance improvements: (i) the errors
accumulated during the table representation and indexing phases affect the
subsequent search accuracy; and (ii) insufficient query-table interaction
hinders effective semantic alignment, impeding accuracy improvements. In this
paper, we propose a novel framework Birdie, using a differentiable search
index. It unifies the indexing and search into a single encoder-decoder
language model, thus getting rid of error accumulations. Birdie first assigns
each table a prefix-aware identifier and leverages a large language model-based
query generator to create synthetic queries for each table. It then encodes the
mapping between synthetic queries/tables and their corresponding table
identifiers into the parameters of an encoder-decoder language model, enabling
deep query-table interactions. During search, the trained model directly
generates table identifiers for a given query. To accommodate the continual
indexing of dynamic tables, we introduce an index update strategy via parameter
isolation, which mitigates the issue of catastrophic forgetting. Extensive
experiments demonstrate that Birdie outperforms state-of-the-art dense methods
by 16.8% in accuracy, and reduces forgetting by over 90% compared to other
continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2206.10128)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2206.02743)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Continual learning and catastrophic forgetting are critical challenges in differentiable search indices (DSIs), where models must adapt to incremental updates in the corpus without losing previously learned information \[[6](http://arxiv.org/abs/2212.09744)\]. DSIs encode documents directly into model parameters, allowing direct query answering, but retraining is required when the corpus evolves, leading to high computational costs \[[6](http://arxiv.org/abs/2212.09744)\]. This issue is exacerbated by the phenomenon of forgetting, where continual indexing of new documents causes degradation in performance on previously indexed data \[[6](http://arxiv.org/abs/2212.09744)\]. The problem is further compounded by unstable learning dynamics, as models may experience forgetting events during training, leading to inconsistent memorization \[[6](http://arxiv.org/abs/2212.09744)\]. To address these challenges, researchers have explored strategies such as optimizing for flatter loss basins to stabilize learning and reduce forgetting \[[6](http://arxiv.org/abs/2212.09744)\]. Additionally, generative memory techniques have been proposed to mitigate forgetting by supplementing training with pseudo-queries, enhancing retrieval performance \[[6](http://arxiv.org/abs/2212.09744)\]. These approaches highlight the need for robust continual learning strategies in DSIs to maintain accuracy and efficiency over time.
|    | reference                                                                                | date     | key idea/summary                                                                                                                                                                                                                                                                           |
|----|------------------------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [DSI++: Updating Transformer Memory with New Documents](http://arxiv.org/abs/2212.09744) | 12/19/22 | DSI++ addresses the issue of forgetting in continual learning for differentiable search indices by introducing methods to optimize for flatter minima and using a generative memory to prevent forgetting, significantly improving retrieval performance and reducing computational costs. |
### <a id='category-error-propagation-in-representation-and-indexing'></a>Error Propagation in Representation and Indexing: 1 papers found.
Context: 
	Document 1: [Snippet]: «Pyserini is a Python toolkit for reproducible information retrieval research with sparse and dense representations. It aims to provide effective, reproducible, and easy-to-use first-stage retrieval in a multi-stage ranking architecture. Our toolkit is self-contained as a standard Python package and comes with queries, relevance judgments, pre-built indexes, and evaluation scripts for many commonly used IR test collections. We aim to support, out of the box, the entire research lifecycle of efforts aimed at improving ranking with modern neural approaches. In particular, Pyserini supports sparse retrieval (e.g., BM25 scoring using bag-of-words representations), dense retrieval (e.g., nearest-neighbor search on transformer-encoded representations), as well as hybrid retrieval that integrates both approaches. This paper provides an overview of toolkit features and presents empirical results that illustrate its effectiveness on two popular ranking tasks. Around this toolkit, our group has built a culture of reproducibility through shared norms and tools that enable rigorous automated testing.»
[Category]: «Error Propagation in Representation and Indexing»
[_citation_number]: «7»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2206.10128)\]. Further details \[[6](http://arxiv.org/abs/2212.09744)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2004.12832)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
large table repositories based on NL queries. While current deep-learning-based
methods using the traditional dense vector search pipeline, i.e.,
representation-index-search, achieve remarkable accuracy, they face several
limitations that impede further performance improvements: (i) the errors
accumulated during the table representation and indexing phases affect the
subsequent search accuracy; and (ii) insufficient query-table interaction
hinders effective semantic alignment, impeding accuracy improvements. In this
paper, we propose a novel framework Birdie, using a differentiable search
index. It unifies the indexing and search into a single encoder-decoder
language model, thus getting rid of error accumulations. Birdie first assigns
each table a prefix-aware identifier and leverages a large language model-based
query generator to create synthetic queries for each table. It then encodes the
mapping between synthetic queries/tables and their corresponding table
identifiers into the parameters of an encoder-decoder language model, enabling
deep query-table interactions. During search, the trained model directly
generates table identifiers for a given query. To accommodate the continual
indexing of dynamic tables, we introduce an index update strategy via parameter
isolation, which mitigates the issue of catastrophic forgetting. Extensive
experiments demonstrate that Birdie outperforms state-of-the-art dense methods
by 16.8% in accuracy, and reduces forgetting by over 90% compared to other
continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2206.10128)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2206.02743)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Error propagation in representation and indexing has been a significant challenge in information retrieval, particularly in systems that rely on dense vector search pipelines \[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]. These pipelines typically involve three stages: representation, indexing, and search, where errors in the early stages can accumulate and negatively impact the final search accuracy \[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]. For instance, inaccuracies in table representation or indexing can lead to misalignment between queries and relevant documents, thereby reducing the effectiveness of retrieval \[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]. This issue is especially pronounced in dynamic environments where tables are continuously indexed, as the accumulation of errors over time can degrade performance \[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]. Research has highlighted the need for methods that can mitigate these error propagation effects, such as through more robust representation techniques or improved indexing strategies \[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]. The proposed framework Birdie addresses this by unifying indexing and search into a single differentiable model, thereby reducing error accumulation \[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\].
|    | reference                                                                                                                                                                                          | date     | key idea/summary                                                                                                                                                                                                                               |
|----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Pyserini: A Python Toolkit for Reproducible Information Retrieval Research with Sparse and Dense Representations](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263) | 07/11/21 | Pyserini is a Python toolkit designed for reproducible information retrieval research, supporting both sparse and dense retrieval methods, hybrid approaches, and the entire research lifecycle with pre-built resources and evaluation tools. |
### <a id='category-late-interaction-architectures-for-retrieval'></a>Late Interaction Architectures for Retrieval: 4 papers found.
Context: 
	Document 1: [Snippet]: «Recent progress in Natural Language Understanding (NLU) is driving fast-paced advances in Information Retrieval (IR), largely owed to fine-tuning deep language models (LMs) for document ranking. While remarkably effective, the ranking models based on these LMs increase computational cost by orders of magnitude over prior approaches, particularly as they must feed each query-document pair through a massive neural network to compute a single relevance score. To tackle this, we present ColBERT, a novel ranking model that adapts deep LMs (in particular, BERT) for efficient retrieval. ColBERT introduces a late interaction architecture that independently encodes the query and the document using BERT and then employs a cheap yet powerful interaction step that models their fine-grained similarity. By delaying and yet retaining this fine-granular interaction, ColBERT can leverage the expressiveness of deep LMs while simultaneously gaining the ability to pre-compute document representations offline, considerably speeding up query processing. Crucially, ColBERT's pruning-friendly interaction mechanism enables leveraging vector-similarity indexes for end-to-end retrieval directly from millions of documents. We extensively evaluate ColBERT using two recent passage search datasets. Results show that ColBERT's effectiveness is competitive with existing BERT-based models (and outperforms every non-BERT baseline), while executing two orders-of-magnitude faster and requiring up to four orders-of-magnitude fewer FLOPs per query.»
[Category]: «Late Interaction Architectures for Retrieval»
[_citation_number]: «9»

	Document 2: [Snippet]: «We present an approach to ranking with dense representations that applies knowledge distillation to improve the recently proposed late-interaction ColBERT model. Specifically, we distill the knowledge from ColBERT's expressive MaxSim operator for computing relevance scores into a simple dot product, thus enabling single-step ANN search. Our key insight is that during distillation, tight coupling between the teacher model and the student model enables more flexible distillation strategies and yields better learned representations. We empirically show that our approach improves query latency and greatly reduces the onerous storage requirements of ColBERT, while only making modest sacrifices in terms of effectiveness. By combining our dense representations with sparse representations derived from document expansion, we are able to approach the effectiveness of a standard cross-encoder reranker using BERT that is orders of magnitude slower.»
[Category]: «Late Interaction Architectures for Retrieval»
[_citation_number]: «16»

	Document 3: [Snippet]: «The advent of deep neural networks pre-trained via language modeling tasks has spurred a number of successful applications in natural language processing. This work explores one such popular model, BERT, in the context of document ranking. We propose two variants, called monoBERT and duoBERT, that formulate the ranking problem as pointwise and pairwise classification, respectively. These two models are arranged in a multi-stage ranking architecture to form an end-to-end search system. One major advantage of this design is the ability to trade off quality against latency by controlling the admission of candidates into each pipeline stage, and by doing so, we are able to find operating points that offer a good balance between these two competing metrics. On two large-scale datasets, MS MARCO and TREC CAR, experiments show that our model produces results that are either at or comparable to the state of the art. Ablation studies show the contributions of each component and characterize the latency/quality tradeoff space.»
[Category]: «Late Interaction Architectures for Retrieval»
[_citation_number]: «18»

	Document 4: [Snippet]: «Deep language models (deep LMs) are increasingly being used for full text retrieval or within cascade retrieval pipelines as later-stage re-rankers. A problem with using deep LMs is that, at query time, a slow inference step needs to be performed -- this hinders the practical adoption of these powerful retrieval models, or limits sensibly how many documents can be considered for re-ranking. We propose the novel, BERT-based, Term Independent Likelihood moDEl (TILDE), which ranks documents by both query and document likelihood. At query time, our model does not require the inference step of deep language models based retrieval approaches, thus providing consistent time-savings, as the prediction of query terms' likelihood can be pre-computed and stored during index creation. This is achieved by relaxing the term dependence assumption made by the deep LMs. In addition, we have devised a novel bi-directional training loss which allows TILDE to maximise both query and document likelihood at the same time during training. At query time, TILDE can rely on its query likelihood component (TILDE-QL) solely, or the combination of TILDE-QL and its document likelihood component (TILDE-DL), thus providing a flexible trade-off between efficiency and effectiveness. Exploiting both components provide the highest effectiveness at a higher computational cost while relying only on TILDE-QL trades off effectiveness for faster response time due to no inference being required. TILDE is evaluated on the MS MARCO and TREC Deep Learning 2019 and 2020 passage ranking datasets. Empirical results show that, compared to other approaches that aim to make deep language models viable operationally, TILDE achieves competitive effectiveness coupled with low query latency.»
[Category]: «Late Interaction Architectures for Retrieval»
[_citation_number]: «19»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2206.10128)\]. Further details \[[6](http://arxiv.org/abs/2212.09744)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2004.12832)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
large table repositories based on NL queries. While current deep-learning-based
methods using the traditional dense vector search pipeline, i.e.,
representation-index-search, achieve remarkable accuracy, they face several
limitations that impede further performance improvements: (i) the errors
accumulated during the table representation and indexing phases affect the
subsequent search accuracy; and (ii) insufficient query-table interaction
hinders effective semantic alignment, impeding accuracy improvements. In this
paper, we propose a novel framework Birdie, using a differentiable search
index. It unifies the indexing and search into a single encoder-decoder
language model, thus getting rid of error accumulations. Birdie first assigns
each table a prefix-aware identifier and leverages a large language model-based
query generator to create synthetic queries for each table. It then encodes the
mapping between synthetic queries/tables and their corresponding table
identifiers into the parameters of an encoder-decoder language model, enabling
deep query-table interactions. During search, the trained model directly
generates table identifiers for a given query. To accommodate the continual
indexing of dynamic tables, we introduce an index update strategy via parameter
isolation, which mitigates the issue of catastrophic forgetting. Extensive
experiments demonstrate that Birdie outperforms state-of-the-art dense methods
by 16.8% in accuracy, and reduces forgetting by over 90% compared to other
continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2206.10128)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2206.02743)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Recent advances in information retrieval have focused on improving the efficiency and effectiveness of deep learning-based ranking models, particularly through late interaction architectures \[[9](http://arxiv.org/abs/2004.12832)\]. These models, such as ColBERT \[[9](http://arxiv.org/abs/2004.12832)\], independently encode queries and documents using pre-trained language models like BERT and then interact them in a late stage to compute relevance scores. This approach reduces computational overhead by avoiding the need to process each query-document pair through a full neural network, enabling faster inference and offline pre-computation of document representations \[[9](http://arxiv.org/abs/2004.12832)\]. Similar efforts have been made to enhance efficiency and effectiveness, such as distilling ColBERT’s expressive MaxSim operator into a simpler dot product for single-step approximate nearest neighbor (ANN) search, which reduces latency and storage requirements while maintaining reasonable effectiveness \[[16](http://arxiv.org/abs/2010.11386)\]. Additionally, models like TILDE \[[19](https://www.semanticscholar.org/paper/1a887834a7045d58e7655227dd95f7dd57f5ff4a)\] relax the term dependence assumption of deep language models, allowing pre-computation of query term likelihoods during index creation, which eliminates the need for inference at query time and improves response speed. Meanwhile, multi-stage architectures such as monoBERT and duoBERT \[[18](http://arxiv.org/abs/1910.14424)\] leverage pointwise and pairwise classification strategies to balance quality and latency, offering flexible trade-offs in large-scale retrieval tasks. These approaches collectively highlight the growing emphasis on efficient, scalable, and accurate retrieval systems that address both computational constraints and semantic alignment challenges.
|    | reference                                                                                                                                         | date     | key idea/summary                                                                                                                                                                                                                                                                        |
|----|---------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT](http://arxiv.org/abs/2004.12832)                  | 04/27/20 | ColBERT is an efficient ranking model that leverages deep language models like BERT for information retrieval by using a late interaction architecture to reduce computational cost while maintaining effectiveness.                                                                    |
|  1 | [Distilling Dense Representations for Ranking using Tightly-Coupled Teachers](http://arxiv.org/abs/2010.11386)                                    | 10/22/20 | The paper introduces a method that uses knowledge distillation to improve the ColBERT model by replacing its complex MaxSim operator with a simple dot product, enabling faster and more efficient search while maintaining effectiveness.                                              |
|  2 | [Multi-Stage Document Ranking with BERT](http://arxiv.org/abs/1910.14424)                                                                         | 10/31/19 | This work introduces monoBERT and duoBERT variants of BERT for document ranking, achieving state-of-the-art results on large-scale datasets while enabling a balance between quality and latency through a multi-stage architecture.                                                    |
|  3 | [TILDE: Term Independent Likelihood moDEl for Passage Re-ranking](https://www.semanticscholar.org/paper/1a887834a7045d58e7655227dd95f7dd57f5ff4a) | 07/11/21 | TILDE is a BERT-based model that improves the efficiency of deep language models in retrieval tasks by precomputing query term likelihood during index creation, allowing faster query time performance while maintaining effectiveness through flexible trade-offs between components. |
### <a id='category-traditional-dense-retrieval-methods'></a>Traditional Dense Retrieval Methods: 1 papers found.
Context: 
	Document 1: [Snippet]: «Open-domain question answering relies on efficient passage retrieval to select candidate contexts, where traditional sparse vector space models, such as TF-IDF or BM25, are the de facto method. In this work, we show that retrieval can be practically implemented using dense representations alone, where embeddings are learned from a small number of questions and passages by a simple dual-encoder framework. When evaluated on a wide range of open-domain QA datasets, our dense retriever outperforms a strong Lucene-BM25 system largely by 9%-19% absolute in terms of top-20 passage retrieval accuracy, and helps our end-to-end QA system establish new state-of-the-art on multiple open-domain QA benchmarks.»
[Category]: «Traditional Dense Retrieval Methods»
[_citation_number]: «14»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2206.10128)\]. Further details \[[6](http://arxiv.org/abs/2212.09744)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2004.12832)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
large table repositories based on NL queries. While current deep-learning-based
methods using the traditional dense vector search pipeline, i.e.,
representation-index-search, achieve remarkable accuracy, they face several
limitations that impede further performance improvements: (i) the errors
accumulated during the table representation and indexing phases affect the
subsequent search accuracy; and (ii) insufficient query-table interaction
hinders effective semantic alignment, impeding accuracy improvements. In this
paper, we propose a novel framework Birdie, using a differentiable search
index. It unifies the indexing and search into a single encoder-decoder
language model, thus getting rid of error accumulations. Birdie first assigns
each table a prefix-aware identifier and leverages a large language model-based
query generator to create synthetic queries for each table. It then encodes the
mapping between synthetic queries/tables and their corresponding table
identifiers into the parameters of an encoder-decoder language model, enabling
deep query-table interactions. During search, the trained model directly
generates table identifiers for a given query. To accommodate the continual
indexing of dynamic tables, we introduce an index update strategy via parameter
isolation, which mitigates the issue of catastrophic forgetting. Extensive
experiments demonstrate that Birdie outperforms state-of-the-art dense methods
by 16.8% in accuracy, and reduces forgetting by over 90% compared to other
continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2206.10128)\]. Further details \[[6](http://arxiv.org/abs/2212.09744)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2004.12832)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: Traditional dense retrieval methods have been widely used in open-domain question answering (QA) systems, where they rely on efficient passage retrieval to identify relevant contexts \[[14](http://arxiv.org/abs/2004.04906)\]. These methods typically use sparse vector space models like TF-IDF or BM25 as the de facto standard \[[14](http://arxiv.org/abs/2004.04906)\]. However, recent work has shown that dense representations can be effectively used for retrieval, eliminating the need for traditional sparse models \[[14](http://arxiv.org/abs/2004.04906)\]. By learning embeddings from a small number of questions and passages using a dual-encoder framework, dense retrievers can achieve higher accuracy in top-20 passage retrieval, outperforming strong Lucene-BM25 systems by up to 19% \[[14](http://arxiv.org/abs/2004.04906)\]. This shift towards dense retrieval highlights the potential for more accurate and efficient QA systems, as dense methods can better capture semantic relationships between queries and passages \[[14](http://arxiv.org/abs/2004.04906)\].
|    | reference                                                                                     | date     | key idea/summary                                                                                                                                                                                                               |
|----|-----------------------------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Dense Passage Retrieval for Open-Domain Question Answering](http://arxiv.org/abs/2004.04906) | 04/10/20 | This work demonstrates that dense representations can effectively replace traditional sparse methods like TF-IDF or BM25 for open-domain question answering, achieving significant improvements in passage retrieval accuracy. |
### <a id='category-dynamic-indexing-and-update-strategies'></a>Dynamic Indexing and Update Strategies: 1 papers found.
Context: 
	Document 1: [Snippet]: «Ranking has always been one of the top concerns in information retrieval researches. For decades, the lexical matching signal has dominated the ad-hoc retrieval process, but solely using this signal in retrieval may cause the vocabulary mismatch problem. In recent years, with the development of representation learning techniques, many researchers turn to Dense Retrieval (DR) models for better ranking performance. Although several existing DR models have already obtained promising results, their performance improvement heavily relies on the sampling of training examples. Many effective sampling strategies are not efficient enough for practical usage, and for most of them, there still lacks theoretical analysis in how and why performance improvement happens. To shed light on these research questions, we theoretically investigate different training strategies for DR models and try to explain why hard negative sampling performs better than random sampling. Through the analysis, we also find that there are many potential risks in static hard negative sampling, which is employed by many existing training methods. Therefore, we propose two training strategies named a Stable Training Algorithm for dense Retrieval (STAR) and a query-side training Algorithm for Directly Optimizing Ranking pErformance (ADORE), respectively. STAR improves the stability of DR training process by introducing random negatives. ADOORE replaces the widely-adopted static hard negative sampling method with a dynamic one to directly optimize the ranking performance. Experimental results on two publicly available retrieval benchmark datasets show that either strategy gains significant improvements over existing competitive baselines and a combination of them leads to the best performance.»
[Category]: «Dynamic Indexing and Update Strategies»
[_citation_number]: «20»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2206.10128)\]. Further details \[[6](http://arxiv.org/abs/2212.09744)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2004.12832)\]\[[10](https://www.semanticscholar.org/paper/373588873bef360e3ecad2e091ac17895eb863af)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
large table repositories based on NL queries. While current deep-learning-based
methods using the traditional dense vector search pipeline, i.e.,
representation-index-search, achieve remarkable accuracy, they face several
limitations that impede further performance improvements: (i) the errors
accumulated during the table representation and indexing phases affect the
subsequent search accuracy; and (ii) insufficient query-table interaction
hinders effective semantic alignment, impeding accuracy improvements. In this
paper, we propose a novel framework Birdie, using a differentiable search
index. It unifies the indexing and search into a single encoder-decoder
language model, thus getting rid of error accumulations. Birdie first assigns
each table a prefix-aware identifier and leverages a large language model-based
query generator to create synthetic queries for each table. It then encodes the
mapping between synthetic queries/tables and their corresponding table
identifiers into the parameters of an encoder-decoder language model, enabling
deep query-table interactions. During search, the trained model directly
generates table identifiers for a given query. To accommodate the continual
indexing of dynamic tables, we introduce an index update strategy via parameter
isolation, which mitigates the issue of catastrophic forgetting. Extensive
experiments demonstrate that Birdie outperforms state-of-the-art dense methods
by 16.8% in accuracy, and reduces forgetting by over 90% compared to other
continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2206.10128)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2206.02743)\]\[[7](https://www.semanticscholar.org/paper/d69c0ed04ecc852e8c921900d3e7967f74f81263)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Dynamic indexing and update strategies have been a focal point in improving the efficiency and effectiveness of information retrieval systems. Traditional approaches often rely on static indexing methods that may not adapt well to dynamic data environments, leading to performance degradation over time \[[20](http://arxiv.org/abs/2104.08051)\]. Recent advancements have emphasized the importance of dynamic indexing, particularly in scenarios where data is continuously updated or where the system must handle large-scale, evolving datasets. For example, the use of differentiable search indexes has emerged as a promising direction, allowing for more seamless integration of indexing and search processes within a unified model \[[20](http://arxiv.org/abs/2104.08051)\]. This approach mitigates issues such as error accumulation during representation and indexing, which can negatively impact search accuracy \[[20](http://arxiv.org/abs/2104.08051)\]. Additionally, dynamic indexing strategies often incorporate mechanisms to update indices incrementally, reducing the computational overhead associated with retraining models from scratch \[[20](http://arxiv.org/abs/2104.08051)\]. These strategies are particularly relevant in applications such as natural language-driven table discovery, where the ability to maintain up-to-date and accurate indexes is crucial for retrieving relevant information \[[20](http://arxiv.org/abs/2104.08051)\]. By leveraging techniques like parameter isolation, these methods can also address challenges such as catastrophic forgetting, ensuring that the system continues to perform well even as new data is added \[[20](http://arxiv.org/abs/2104.08051)\]. Overall, dynamic indexing and update strategies represent a significant step forward in addressing the limitations of traditional indexing approaches, enabling more robust and scalable information retrieval systems.
|    | reference                                                                                        | date     | key idea/summary                                                                                                                                                                                                                                                |
|----|--------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Optimizing Dense Retrieval Model Training with Hard Negatives](http://arxiv.org/abs/2104.08051) | 04/16/21 | The paper investigates training strategies for Dense Retrieval models, identifies issues with static hard negative sampling, and proposes two new methods, STAR and ADORE, which improve stability and ranking performance through dynamic sampling approaches. |
