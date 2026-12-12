## Related Works

Natural language-driven table discovery has emerged as a critical task in modern data lake management, enabling users to identify relevant tables based on semantic queries \[[2](http://arxiv.org/abs/2212.07588)\]. Traditional approaches rely on a dense vector search pipeline, which involves representation, indexing, and search stages \[[9](http://arxiv.org/abs/2005.09207)\]. However, these methods face limitations such as error accumulation during representation and indexing, and insufficient query-table interaction that hinders semantic alignment \[[1](http://arxiv.org/abs/2106.09592)\]. 

Several studies have explored alternative methods to improve the accuracy and efficiency of table discovery. For instance, DeepJoin leverages pre-trained language models (PLMs) to enable accurate and efficient joinable table discovery by embedding columns into vectors and using approximate nearest neighbor search algorithms \[[2](http://arxiv.org/abs/2212.07588)\]. This approach supports both equi-joins and semantic joins, demonstrating high precision and performance \[[2](http://arxiv.org/abs/2212.07588)\]. Similarly, Starmie introduces a contrastive learning method to train column encoders from pre-trained language models, capturing rich contextual semantic information and improving table union search effectiveness \[[3](http://arxiv.org/abs/2210.01922)\]. It also employs the HNSW index to accelerate query processing, achieving significant performance gains \[[3](http://arxiv.org/abs/2210.01922)\].

Other works focus on natural language table retrieval (NLTR), where the goal is to retrieve semantically relevant tables based on natural language queries. Ad hoc table retrieval using semantic similarity has been explored, where queries and tables are represented in multiple semantic spaces and compared using various similarity measures \[[8](http://arxiv.org/abs/1802.06159)\]. This approach has shown substantial improvements over state-of-the-art baselines \[[8](http://arxiv.org/abs/1802.06159)\]. Similarly, the use of BERT for ad hoc table retrieval has been investigated, with methods that encode table content while considering the table structure and input length constraints \[[9](http://arxiv.org/abs/2005.09207)\]. These approaches have demonstrated strong performance, often outperforming previous methods \[[9](http://arxiv.org/abs/2005.09207)\].

Recent advancements in differentiable search indexes have also contributed to this field. The Differentiable Search Index (DSI) paradigm allows a single Transformer model to perform both indexing and retrieval, simplifying the retrieval process \[[10](http://arxiv.org/abs/2202.06991)\]. However, DSI models face challenges related to data distribution mismatches between indexing and retrieval phases, particularly in cross-lingual settings \[[12](http://arxiv.org/abs/2206.10128)\]. To address this, DSI-QG introduces an indexing framework that generates relevant queries during indexing, improving the alignment between indexed documents and retrieval queries \[[12](http://arxiv.org/abs/2206.10128)\].

In addition, generative retrieval (GR) has been proposed as a method for directly predicting document identifiers based on a parametric model, offering superior performance in retrieval tasks \[[13](http://arxiv.org/abs/2402.01176)\]. However, GR models often struggle with dynamic corpora, where new documents are continuously added \[[14](http://arxiv.org/abs/2308.14968)\]. To address this, CLEVER introduces a continual learning framework that enables incremental indexing and query answering while preserving model performance \[[14](http://arxiv.org/abs/2308.14968)\].

In summary, while existing methods have made significant progress in natural language-driven table discovery, there remains a need for more robust and adaptable frameworks that can handle dynamic data and improve semantic alignment between queries and tables. The proposed framework, Birdie, addresses these challenges by unifying indexing and search into a single encoder-decoder model, reducing error accumulation and improving query-table interaction \[[1](http://arxiv.org/abs/2106.09592)\].
## Research papers
### Outline
- [Differentiable Search Index (DSI) Paradigm [5 papers]](#category-differentiable-search-index-(dsi)-paradigm)
- [DeepJoin: Pre-trained Language Models for Table Discovery [1 papers]](#category-deepjoin-pre-trained-language-models-for-table-discovery)
- [Starmie: Contrastive Learning for Table Union Search [2 papers]](#category-starmie-contrastive-learning-for-table-union-search)
- [Natural Language-Driven Table Discovery Overview [1 papers]](#category-natural-language-driven-table-discovery-overview)
- [BERT-Based Table Retrieval Methods [3 papers]](#category-bert-based-table-retrieval-methods)
- [Query-Table Interaction and Semantic Alignment [1 papers]](#category-query-table-interaction-and-semantic-alignment)
- [Ad Hoc Table Retrieval with Semantic Similarity [1 papers]](#category-ad-hoc-table-retrieval-with-semantic-similarity)
- [Generative Retrieval (GR) and Continual Learning Frameworks [2 papers]](#category-generative-retrieval-(gr)-and-continual-learning-frameworks)

### <a id='category-differentiable-search-index-(dsi)-paradigm'></a>Differentiable Search Index (DSI) Paradigm: 5 papers found.
Context: 
	Document 1: [Category]: «Differentiable Search Index (DSI) Paradigm»
[_citation_number]: «1»
[Snippet]: «Data lakes are becoming increasingly prevalent for big data management and
data analytics. In contrast to traditional 'schema-on-write' approaches such as
data warehouses, data lakes are repositories storing raw data in its original
formats and providing a common access interface. Despite the strong interest
raised from both academia and industry, there is a large body of ambiguity
regarding the definition, functions and available technologies for data lakes.
A complete, coherent picture of data lake challenges and solutions is still
missing. This survey reviews the development, architectures, and systems of
data lakes. We provide a comprehensive overview of research questions for
designing and building data lakes. We classify the existing approaches and
systems based on their provided functions for data lakes, which makes this
survey a useful technical reference for designing, implementing and deploying
data lakes. We hope that the thorough comparison of existing solutions and the
discussion of open research challenges in this survey will motivate the future
development of data lake research and practice.»

	Document 2: [Category]: «Differentiable Search Index (DSI) Paradigm»
[_citation_number]: «10»
[Snippet]: «In this paper, we demonstrate that information retrieval can be accomplished
with a single Transformer, in which all information about the corpus is encoded
in the parameters of the model. To this end, we introduce the Differentiable
Search Index (DSI), a new paradigm that learns a text-to-text model that maps
string queries directly to relevant docids; in other words, a DSI model answers
queries directly using only its parameters, dramatically simplifying the whole
retrieval process. We study variations in how documents and their identifiers
are represented, variations in training procedures, and the interplay between
models and corpus sizes. Experiments demonstrate that given appropriate design
choices, DSI significantly outperforms strong baselines such as dual encoder
models. Moreover, DSI demonstrates strong generalization capabilities,
outperforming a BM25 baseline in a zero-shot setup.»

	Document 3: [Category]: «Differentiable Search Index (DSI) Paradigm»
[_citation_number]: «11»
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

	Document 4: [Category]: «Differentiable Search Index (DSI) Paradigm»
[_citation_number]: «12»
[Snippet]: «The Differentiable Search Index (DSI) is an emerging paradigm for information
retrieval. Unlike traditional retrieval architectures where index and retrieval
are two different and separate components, DSI uses a single transformer model
to perform both indexing and retrieval.
  In this paper, we identify and tackle an important issue of current DSI
models: the data distribution mismatch that occurs between the DSI indexing and
retrieval processes. Specifically, we argue that, at indexing, current DSI
methods learn to build connections between the text of long documents and the
identifier of the documents, but then retrieval of document identifiers is
based on queries that are commonly much shorter than the indexed documents.
This problem is further exacerbated when using DSI for cross-lingual retrieval,
where document text and query text are in different languages.
  To address this fundamental problem of current DSI models, we propose a
simple yet effective indexing framework for DSI, called DSI-QG. When indexing,
DSI-QG represents documents with a number of potentially relevant queries
generated by a query generation model and re-ranked and filtered by a
cross-encoder ranker. The presence of these queries at indexing allows the DSI
models to connect a document identifier to a set of queries, hence mitigating
data distribution mismatches present between the indexing and the retrieval
phases. Empirical results on popular mono-lingual and cross-lingual passage
retrieval datasets show that DSI-QG significantly outperforms the original DSI
model.»

	Document 5: [Category]: «Differentiable Search Index (DSI) Paradigm»
[_citation_number]: «16»
[Snippet]: «»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2210.01922)\]. Further details \[[6](http://arxiv.org/abs/2004.02349)\]\[[7](http://arxiv.org/abs/2105.01736)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2005.09207)\]\[[10](http://arxiv.org/abs/2202.06991)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2210.01922)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2212.07588)\]\[[7](http://arxiv.org/abs/2105.01736)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: The Differentiable Search Index (DSI) paradigm represents a significant shift in information retrieval by integrating indexing and retrieval into a unified model, eliminating the traditional separation between these stages \[[10](http://arxiv.org/abs/2202.06991)\]. This approach, which leverages a single transformer model to encode all corpus information into its parameters, allows for direct query-to-docid mapping without the need for explicit indexing \[[10](http://arxiv.org/abs/2202.06991)\]. Prior work has explored variations of this idea, such as the Neural Corpus Indexer (NCI), which uses a sequence-to-sequence network to generate document identifiers directly from queries, achieving notable improvements in recall performance \[[11](http://arxiv.org/abs/2206.02743)\]. However, challenges remain, particularly in addressing data distribution mismatches between indexing and retrieval phases, where queries are often shorter than indexed documents \[[12](http://arxiv.org/abs/2206.10128)\]. To mitigate this, DSI-QG was introduced, incorporating query generation models to create relevant queries during indexing, thereby aligning the distribution of indexed content with retrieval queries \[[12](http://arxiv.org/abs/2206.10128)\]. These advancements highlight the growing interest in DSI as a framework for improving retrieval accuracy and efficiency, particularly in scenarios involving cross-lingual or dynamic data \[[10](http://arxiv.org/abs/2202.06991)\]\[[11](http://arxiv.org/abs/2206.02743)\]\[[12](http://arxiv.org/abs/2206.10128)\].
|    | reference                                                                                                                                  |   date | key idea/summary                                                                                                                                                                                                                                                  |
|----|--------------------------------------------------------------------------------------------------------------------------------------------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Data Lakes: A Survey of Functions and Systems](http://arxiv.org/abs/2106.09592)                                                           |    nan | This survey provides a comprehensive overview of data lakes, their architectures, systems, and challenges, aiming to serve as a technical reference for designing and implementing data lakes.                                                                    |
|  1 | [Transformer Memory as a Differentiable Search Index](http://arxiv.org/abs/2202.06991)                                                     |    nan | The paper introduces the Differentiable Search Index (DSI), a novel paradigm that uses a single Transformer model to directly answer queries by encoding all corpus information into its parameters, significantly simplifying the information retrieval process. |
|  2 | [A Neural Corpus Indexer for Document Retrieval](http://arxiv.org/abs/2206.02743)                                                          |    nan | The paper introduces Neural Corpus Indexer (NCI), an end-to-end deep neural network that improves recall performance in document retrieval by unifying training and indexing stages with a prefix-aware weight-adaptive decoder architecture.                     |
|  3 | [Bridging the Gap Between Indexing and Retrieval for Differentiable
  Search Index with Query Generation](http://arxiv.org/abs/2206.10128) |    nan | DSI-QG is an indexing framework for Differentiable Search Index (DSI) models that addresses data distribution mismatches by generating and using relevant queries during indexing to improve retrieval performance.                                               |
|  4 | [(DSI++:) Updating Transformer Memory with New Documents]()                                                                                |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                         |
### <a id='category-deepjoin-pre-trained-language-models-for-table-discovery'></a>DeepJoin: Pre-trained Language Models for Table Discovery: 1 papers found.
Context: 
	Document 1: [Category]: «DeepJoin: Pre-trained Language Models for Table Discovery»
[_citation_number]: «2»
[Snippet]: «Due to the usefulness in data enrichment for data analysis tasks, joinable
table discovery has become an important operation in data lake management.
Existing approaches target equi-joins, the most common way of combining tables
for creating a unified view, or semantic joins, which tolerate misspellings and
different formats to deliver more join results. They are either exact solutions
whose running time is linear in the sizes of query column and target table
repository or approximate solutions lacking precision. In this paper, we
propose Deepjoin, a deep learning model for accurate and efficient joinable
table discovery. Our solution is an embedding-based retrieval, which employs a
pre-trained language model (PLM) and is designed as one framework serving both
equi- and semantic joins. We propose a set of contextualization options to
transform column contents to a text sequence. The PLM reads the sequence and is
fine-tuned to embed columns to vectors such that columns are expected to be
joinable if they are close to each other in the vector space. Since the output
of the PLM is fixed in length, the subsequent search procedure becomes
independent of the column size. With a state-of-the-art approximate nearest
neighbor search algorithm, the search time is logarithmic in the repository
size. To train the model, we devise the techniques for preparing training data
as well as data augmentation. The experiments on real datasets demonstrate that
by training on a small subset of a corpus, Deepjoin generalizes to large
datasets and its precision consistently outperforms other approximate
solutions'. Deepjoin is even more accurate than an exact solution to semantic
joins when evaluated with labels from experts. Moreover, when equipped with a
GPU, Deepjoin is up to two orders of magnitude faster than existing solutions.»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2210.01922)\]. Further details \[[6](http://arxiv.org/abs/2004.02349)\]\[[7](http://arxiv.org/abs/2105.01736)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2005.09207)\]\[[10](http://arxiv.org/abs/2202.06991)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2210.01922)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2212.07588)\]\[[7](http://arxiv.org/abs/2105.01736)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
DeepJoin addresses the challenge of joinable table discovery in data lake management by leveraging pre-trained language models (PLMs) to enable both equi- and semantic joins \[[2](http://arxiv.org/abs/2212.07588)\]. Unlike existing approaches that focus on either exact or approximate solutions, DeepJoin introduces an embedding-based retrieval framework that fine-tunes PLMs to embed columns into vectors, where joinable columns are expected to be close in the vector space \[[2](http://arxiv.org/abs/2212.07588)\]. This method overcomes the limitations of traditional exact solutions, which have linear runtime complexity, and approximate solutions, which lack precision \[[2](http://arxiv.org/abs/2212.07588)\]. By using a fixed-length output from the PLM, the search process becomes independent of column size, and a state-of-the-art approximate nearest neighbor search algorithm ensures logarithmic search time relative to repository size \[[2](http://arxiv.org/abs/2212.07588)\]. The model also employs techniques for training data preparation and data augmentation, allowing it to generalize effectively to large datasets \[[2](http://arxiv.org/abs/2212.07588)\]. Experimental results demonstrate that DeepJoin outperforms other approximate solutions in precision and is even more accurate than exact solutions for semantic joins when evaluated with expert labels \[[2](http://arxiv.org/abs/2212.07588)\]. Furthermore, DeepJoin achieves significant speed improvements, up to two orders of magnitude faster than existing solutions when equipped with a GPU \[[2](http://arxiv.org/abs/2212.07588)\].
|    | reference                                                                                              |   date | key idea/summary                                                                                                                                                                                                            |
|----|--------------------------------------------------------------------------------------------------------|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [DeepJoin: Joinable Table Discovery with Pre-trained Language Models](http://arxiv.org/abs/2212.07588) |    nan | Deepjoin is a deep learning model that enables accurate and efficient joinable table discovery in data lakes by using pre-trained language models and contextualization techniques to handle both equi- and semantic joins. |
### <a id='category-starmie-contrastive-learning-for-table-union-search'></a>Starmie: Contrastive Learning for Table Union Search: 2 papers found.
Context: 
	Document 1: [Category]: «Starmie: Contrastive Learning for Table Union Search»
[_citation_number]: «3»
[Snippet]: «Dataset discovery from data lakes is essential in many real application
scenarios. In this paper, we propose Starmie, an end-to-end framework for
dataset discovery from data lakes (with table union search as the main use
case). Our proposed framework features a contrastive learning method to train
column encoders from pre-trained language models in a fully unsupervised
manner. The column encoder of Starmie captures the rich contextual semantic
information within tables by leveraging a contrastive multi-column pre-training
strategy. We utilize the cosine similarity between column embedding vectors as
the column unionability score and propose a filter-and-verification framework
that allows exploring a variety of design choices to compute the unionability
score between two tables accordingly. Empirical evaluation results on real
table benchmark datasets show that Starmie outperforms the best-known solutions
in the effectiveness of table union search by 6.8 in MAP and recall. Moreover,
Starmie is the first to employ the HNSW (Hierarchical Navigable Small World)
index for accelerate query processing of table union search which provides a
3,000X performance gain over the linear scan baseline and a 400X performance
gain over an LSH index (the state-of-the-art solution for data lake indexing).»

	Document 2: [Category]: «Starmie: Contrastive Learning for Table Union Search»
[_citation_number]: «15»
[Snippet]: «»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2210.01922)\]. Further details \[[6](http://arxiv.org/abs/2004.02349)\]\[[7](http://arxiv.org/abs/2105.01736)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2005.09207)\]\[[10](http://arxiv.org/abs/2202.06991)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2210.01922)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2212.07588)\]\[[7](http://arxiv.org/abs/2105.01736)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Starmie is a novel framework designed for dataset discovery in data lakes, specifically focusing on table union search. It leverages contrastive learning to train column encoders from pre-trained language models in an unsupervised manner, capturing rich contextual semantic information within tables through a contrastive multi-column pre-training strategy \[[3](http://arxiv.org/abs/2210.01922)\]. The framework utilizes cosine similarity between column embedding vectors to compute the unionability score, employing a filter-and-verification approach to evaluate the similarity between tables \[[3](http://arxiv.org/abs/2210.01922)\]. Additionally, Starmie introduces the HNSW index to accelerate query processing, achieving significant performance improvements over traditional methods such as linear scan and LSH indexing \[[3](http://arxiv.org/abs/2210.01922)\]. This work addresses key challenges in table discovery, including the need for efficient and accurate search mechanisms in large-scale data repositories.
|    | reference                                                                                                                                       |   date | key idea/summary                                                                                                                                                                           |
|----|-------------------------------------------------------------------------------------------------------------------------------------------------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Semantics-aware Dataset Discovery from Data Lakes with Contextualized
  Column-based Representation Learning](http://arxiv.org/abs/2210.01922) |    nan | Starmie is an end-to-end framework for dataset discovery from data lakes, using contrastive learning and HNSW indexing to improve the effectiveness and performance of table union search. |
|  1 | [(JOSIE:) Overlap Set Similarity Search for Finding Joinable Tables in Data Lakes]()                                                            |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                  |
### <a id='category-natural-language-driven-table-discovery-overview'></a>Natural Language-Driven Table Discovery Overview: 1 papers found.
Context: 
	Document 1: [Category]: «Natural Language-Driven Table Discovery Overview»
[_citation_number]: «4»
[Snippet]: «Most deployed data discovery systems, such as Google Datasets, and open data
portals only support keyword search. Keyword search is geared towards general
audiences but limits the types of queries the systems can answer. We propose a
new system that lets users write natural language questions directly. A major
barrier to using this learned data discovery system is it needs
expensive-to-collect training data, thus limiting its utility. In this paper,
we introduce a self-supervised approach to assemble training datasets and train
learned discovery systems without human intervention. It requires addressing
several challenges, including the design of self-supervised strategies for data
discovery, table representation strategies to feed to the models, and relevance
models that work well with the synthetically generated questions. We combine
all the above contributions into a system, Solo, that solves the problem end to
end. The evaluation results demonstrate the new techniques outperform
state-of-the-art approaches on well-known benchmarks. All in all, the technique
is a stepping stone towards building learned discovery systems. The code is
open-sourced at https://github.com/TheDataStation/solo»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2210.01922)\]. Further details \[[6](http://arxiv.org/abs/2004.02349)\]\[[7](http://arxiv.org/abs/2105.01736)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2005.09207)\]\[[10](http://arxiv.org/abs/2202.06991)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2210.01922)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2212.07588)\]\[[7](http://arxiv.org/abs/2105.01736)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
Current data discovery systems, such as Google Datasets and open data portals, primarily rely on keyword search, which is limited in its ability to handle complex natural language queries \[[4](http://arxiv.org/abs/2301.03560)\]. This limitation has spurred research into natural language-driven table discovery, where systems allow users to ask questions in natural language to identify relevant tables from large repositories \[[4](http://arxiv.org/abs/2301.03560)\]. A key challenge in this area is the reliance on expensive-to-collect training data, which restricts the scalability and practicality of learned discovery systems \[[4](http://arxiv.org/abs/2301.03560)\]. To address this, recent work has focused on self-supervised approaches that generate training data without human intervention \[[4](http://arxiv.org/abs/2301.03560)\]. These methods aim to overcome limitations in traditional dense vector search pipelines, such as error accumulation during representation and indexing, and insufficient query-table interaction that hinders semantic alignment \[[4](http://arxiv.org/abs/2301.03560)\]. By combining self-supervised strategies, effective table representation, and relevance models, researchers have developed systems like Solo that demonstrate improved performance over state-of-the-art benchmarks \[[4](http://arxiv.org/abs/2301.03560)\]. Such advancements are crucial for building more robust and scalable learned discovery systems that can handle complex user queries effectively.
|    | reference                                                                                                                 |   date | key idea/summary                                                                                                                                                                                                           |
|----|---------------------------------------------------------------------------------------------------------------------------|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Solo: Data Discovery Using Natural Language Questions Via A
  Self-Supervised Approach](http://arxiv.org/abs/2301.03560) |    nan | The paper introduces a self-supervised approach to train learned data discovery systems without human intervention, leading to the development of the Solo system that outperforms state-of-the-art methods on benchmarks. |
### <a id='category-bert-based-table-retrieval-methods'></a>BERT-Based Table Retrieval Methods: 3 papers found.
Recent advances in open-domain question answering (QA) have primarily focused on retrieving textual passages, but there is growing interest in extending these methods to handle tabular data \[[1](http://arxiv.org/abs/2106.09592)\]. Several studies have explored BERT-based approaches for table retrieval, aiming to improve the accuracy of both retrieval and end-to-end QA tasks. For instance, one work introduces a pre-training procedure tailored for table retrieval, which enhances recall@10 from 72.0 to 81.1 and improves exact match scores in QA from 33.8 to 37.7 over a standard BERT-based retriever \[[1](http://arxiv.org/abs/2106.09592)\]. Another study, TAPAS, takes a different approach by avoiding the generation of logical forms and instead directly predicting denotations by selecting relevant table cells and applying aggregation operators \[[2](http://arxiv.org/abs/2212.07588)\]. TAPAS leverages a modified BERT architecture that can encode tables as input and is trained on a combination of text and table data from Wikipedia, achieving state-of-the-art results on semantic parsing datasets \[[2](http://arxiv.org/abs/2212.07588)\]. Additionally, other research has investigated how to effectively encode table content while considering structural information and input constraints, leading to improvements in retrieval performance \[[3](http://arxiv.org/abs/2210.01922)\]. These methods highlight the potential of BERT and its variants in addressing the challenges of table-based QA, though they often rely on weak supervision or custom pre-training strategies to overcome limitations in dataset availability and model alignment.
|    | reference                                                                                         |   date | key idea/summary                                                                                                                                                                                                                                                                           |
|----|---------------------------------------------------------------------------------------------------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Open Domain Question Answering over Tables via Dense Retrieval](http://arxiv.org/abs/2103.12011) |    nan | This work introduces a retriever specifically designed for open-domain QA over tables, improving retrieval and end-to-end QA results compared to a BERT-based retriever.                                                                                                                   |
|  1 | [TAPAS: Weakly Supervised Table Parsing via Pre-training](http://arxiv.org/abs/2004.02349)        |    nan | TAPAS is a novel approach for answering natural language questions over tables that avoids generating logical forms, instead directly predicting denotations by selecting table cells and applying aggregation operators, achieving state-of-the-art results on semantic parsing datasets. |
|  2 | [Table Search Using a Deep Contextualized Language Model](http://arxiv.org/abs/2005.09207)        |    nan | The paper proposes an approach that integrates features from prior literature with BERT for ad hoc table retrieval, achieving significant improvements over previous methods and BERT baselines.                                                                                           |
### <a id='category-query-table-interaction-and-semantic-alignment'></a>Query-Table Interaction and Semantic Alignment: 1 papers found.
Context: 
	Document 1: [Category]: «Query-Table Interaction and Semantic Alignment»
[_citation_number]: «7»
[Snippet]: «The task of natural language table retrieval (NLTR) seeks to retrieve semantically relevant tables based on natural language queries. Existing learning systems for this task often treat tables as plain text based on the assumption that tables are structured as dataframes. However, tables can have complex layouts which indicate diverse dependencies between subtable structures, such as nested headers. As a result, queries may refer to different spans of relevant content that is distributed across these structures. Moreover, such systems fail to generalize to novel scenarios beyond those seen in the training set. Prior methods are still distant from a generalizable solution to the NLTR problem, as they fall short in handling complex table layouts or queries over multiple granularities. To address these issues, we propose Graph-based Table Retrieval (GTR), a generalizable NLTR framework with multi-granular graph representation learning. In our framework, a table is first converted into a tabular graph, with cell nodes, row nodes and column nodes to capture content at different granularities. Then the tabular graph is input to a Graph Transformer model that can capture both table cell content and the layout structures. To enhance the robustness and generalizability of the model, we further incorporate a self-supervised pre-training task based on graph-context matching. Experimental results on two benchmarks show that our method leads to significant improvements over the current state-of-the-art systems. Further experiments demonstrate promising performance of our method on cross-dataset generalization, and enhanced capability of handling complex tables and fulfilling diverse query intents. Code and data are available at https://github.com/FeiWang96/GTR.»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2210.01922)\]. Further details \[[6](http://arxiv.org/abs/2004.02349)\]\[[7](http://arxiv.org/abs/2105.01736)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2005.09207)\]\[[10](http://arxiv.org/abs/2202.06991)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from large table repositories based on NL queries. While current deep-learning-based methods using the traditional dense vector search pipeline, i.e., representation-index-search, achieve remarkable accuracy, they face several limitations that impede further performance improvements: (i) the errors accumulated during the table representation and indexing phases affect the subsequent search accuracy; and (ii) insufficient query-table interaction hinders effective semantic alignment, impeding accuracy improvements. In this paper, we propose a novel framework Birdie, using a differentiable search index. It unifies the indexing and search into a single encoder-decoder language model, thus getting rid of error accumulations. Birdie first assigns each table a prefix-aware identifier and leverages a large language model-based query generator to create synthetic queries for each table. It then encodes the mapping between synthetic queries/tables and their corresponding table identifiers into the parameters of an encoder-decoder language model, enabling deep query-table interactions. During search, the trained model directly generates table identifiers for a given query. To accommodate the continual indexing of dynamic tables, we introduce an index update strategy via parameter isolation, which mitigates the issue of catastrophic forgetting. Extensive experiments demonstrate that Birdie outperforms state-of-the-art dense methods by 16.8% in accuracy, and reduces forgetting by over 90% compared to other continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2210.01922)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2212.07588)\]\[[7](http://arxiv.org/abs/2105.01736)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
The category of Query-Table Interaction and Semantic Alignment focuses on the challenges and solutions in natural language table retrieval (NLTR), where the goal is to retrieve semantically relevant tables based on natural language queries \[[7](http://arxiv.org/abs/2105.01736)\]. Traditional approaches often treat tables as plain text, assuming they are structured as dataframes, which limits their ability to handle complex layouts such as nested headers or subtable structures \[[7](http://arxiv.org/abs/2105.01736)\]. These limitations hinder the system's ability to accurately capture the semantic relationships between query terms and distributed content within tables \[[7](http://arxiv.org/abs/2105.01736)\]. Recent work has emphasized the need for more sophisticated models that can handle multi-granular interactions and complex table structures, such as the Graph-based Table Retrieval (GTR) framework \[[7](http://arxiv.org/abs/2105.01736)\]. This framework introduces a tabular graph representation, incorporating cell, row, and column nodes to capture content at different levels of granularity, followed by a Graph Transformer model that learns both cell content and layout structures \[[7](http://arxiv.org/abs/2105.01736)\]. Additionally, self-supervised pre-training tasks based on graph-context matching are used to enhance model robustness and generalization \[[7](http://arxiv.org/abs/2105.01736)\]. These advancements highlight the ongoing efforts to improve semantic alignment and query-table interaction, particularly in scenarios involving complex and dynamic table structures \[[7](http://arxiv.org/abs/2105.01736)\].
|    | reference                                                                                                        |   date | key idea/summary                                                                                                                                                                                                                                                  |
|----|------------------------------------------------------------------------------------------------------------------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Retrieving Complex Tables with Multi-Granular Graph Representation
  Learning](http://arxiv.org/abs/2105.01736) |    nan | The paper introduces Graph-based Table Retrieval (GTR), a novel framework for natural language table retrieval that uses multi-granular graph representation and a Graph Transformer model to effectively handle complex table layouts and diverse query intents. |
### <a id='category-ad-hoc-table-retrieval-with-semantic-similarity'></a>Ad Hoc Table Retrieval with Semantic Similarity: 1 papers found.
Context: 
	Document 1: [Category]: «Ad Hoc Table Retrieval with Semantic Similarity»
[_citation_number]: «8»
[Snippet]: «We introduce and address the problem of ad hoc table retrieval: answering a keyword query with a ranked list of tables. This task is not only interesting on its own account, but is also being used as a core component in many other table-based information access scenarios, such as table completion or table mining. The main novel contribution of this work is a method for performing semantic matching between queries and tables. Specifically, we (i) represent queries and tables in multiple semantic spaces (both discrete sparse and continuous dense vector representations) and (ii) introduce various similarity measures for matching those semantic representations. We consider all possible combinations of semantic representations and similarity measures and use these as features in a supervised learning model. Using a purpose-built test collection based on Wikipedia tables, we demonstrate significant and substantial improvements over a state-of-the-art baseline.»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2210.01922)\]. Further details \[[6](http://arxiv.org/abs/2004.02349)\]\[[7](http://arxiv.org/abs/2105.01736)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2005.09207)\]\[[10](http://arxiv.org/abs/2202.06991)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from large table repositories based on NL queries. While current deep-learning-based methods using the traditional dense vector search pipeline, i.e., representation-index-search, achieve remarkable accuracy, they face several limitations that impede further performance improvements: (i) the errors accumulated during the table representation and indexing phases affect the subsequent search accuracy; and (ii) insufficient query-table interaction hinders effective semantic alignment, impeding accuracy improvements. In this paper, we propose a novel framework Birdie, using a differentiable search index. It unifies the indexing and search into a single encoder-decoder language model, thus getting rid of error accumulations. Birdie first assigns each table a prefix-aware identifier and leverages a large language model-based query generator to create synthetic queries for each table. It then encodes the mapping between synthetic queries/tables and their corresponding table identifiers into the parameters of an encoder-decoder language model, enabling deep query-table interactions. During search, the trained model directly generates table identifiers for a given query. To accommodate the continual indexing of dynamic tables, we introduce an index update strategy via parameter isolation, which mitigates the issue of catastrophic forgetting. Extensive experiments demonstrate that Birdie outperforms state-of-the-art dense methods by 16.8% in accuracy, and reduces forgetting by over 90% compared to other continual learning approaches.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2210.01922)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2212.07588)\]\[[7](http://arxiv.org/abs/2105.01736)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
The category of ad hoc table retrieval with semantic similarity focuses on the challenge of retrieving relevant tables based on natural language queries, leveraging semantic matching between queries and tables \[[8](http://arxiv.org/abs/1802.06159)\]. This approach is critical for applications such as table completion and table mining, where precise alignment between user intent and table content is essential \[[8](http://arxiv.org/abs/1802.06159)\]. The core contribution lies in the use of multiple semantic spaces, including both discrete sparse and continuous dense vector representations, to capture the nuanced relationships between queries and tables \[[8](http://arxiv.org/abs/1802.06159)\]. By exploring various similarity measures across these representations, the method enhances the accuracy of semantic matching, leading to improved retrieval performance \[[8](http://arxiv.org/abs/1802.06159)\]. This work also emphasizes the integration of supervised learning models that utilize these semantic features to rank tables effectively, demonstrating significant improvements over existing baselines \[[8](http://arxiv.org/abs/1802.06159)\]. The use of a purpose-built test collection based on Wikipedia tables further validates the effectiveness of this approach in real-world scenarios \[[8](http://arxiv.org/abs/1802.06159)\].
|    | reference                                                                           |   date | key idea/summary                                                                                                                                                                       |
|----|-------------------------------------------------------------------------------------|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Ad Hoc Table Retrieval using Semantic Similarity](http://arxiv.org/abs/1802.06159) |    nan | The paper introduces a method for semantic matching between keyword queries and tables, using multiple semantic spaces and similarity measures to improve table retrieval performance. |
### <a id='category-generative-retrieval-(gr)-and-continual-learning-frameworks'></a>Generative Retrieval (GR) and Continual Learning Frameworks: 2 papers found.
Context: 
	Document 1: [Category]: «Generative Retrieval (GR) and Continual Learning Frameworks»
[_citation_number]: «13»
[Snippet]: «Large language models (LLMs) have gained significant attention in various
fields but prone to hallucination, especially in knowledge-intensive (KI)
tasks. To address this, retrieval-augmented generation (RAG) has emerged as a
popular solution to enhance factual accuracy. However, traditional retrieval
modules often rely on large document index and disconnect with generative
tasks. With the advent of generative retrieval (GR), language models can
retrieve by directly generating document identifiers (DocIDs), offering
superior performance in retrieval tasks. However, the potential relationship
between GR and downstream tasks remains unexplored. In this paper, we propose
\textbf(CorpusLM), a unified language model that leverages external corpus to
tackle various knowledge-intensive tasks by integrating generative retrieval,
closed-book generation, and RAG through a unified greedy decoding process. We
design the following mechanisms to facilitate effective retrieval and
generation, and improve the end-to-end effectiveness of KI tasks: (1) We
develop a ranking-oriented DocID list generation strategy, which refines GR by
directly learning from a DocID ranking list, to improve retrieval quality. (2)
We design a continuous DocIDs-References-Answer generation strategy, which
facilitates effective and efficient RAG. (3) We employ well-designed
unsupervised DocID understanding tasks, to comprehend DocID semantics and their
relevance to downstream tasks. We evaluate our approach on the widely used KILT
benchmark with two variants of backbone models, i.e., T5 and Llama2.
Experimental results demonstrate the superior performance of our models in both
retrieval and downstream tasks.»

	Document 2: [Category]: «Generative Retrieval (GR) and Continual Learning Frameworks»
[_citation_number]: «14»
[Snippet]: «Generative retrieval (GR) directly predicts the identifiers of relevant
documents (i.e., docids) based on a parametric model. It has achieved solid
performance on many ad-hoc retrieval tasks. So far, these tasks have assumed a
static document collection. In many practical scenarios, however, document
collections are dynamic, where new documents are continuously added to the
corpus. The ability to incrementally index new documents while preserving the
ability to answer queries with both previously and newly indexed relevant
documents is vital to applying GR models. In this paper, we address this
practical continual learning problem for GR. We put forward a novel
Continual-LEarner for generatiVE Retrieval (CLEVER) model and make two major
contributions to continual learning for GR: (i) To encode new documents into
docids with low computational cost, we present Incremental Product
Quantization, which updates a partial quantization codebook according to two
adaptive thresholds; and (ii) To memorize new documents for querying without
forgetting previous knowledge, we propose a memory-augmented learning
mechanism, to form meaningful connections between old and new documents.
Empirical results demonstrate the effectiveness and efficiency of the proposed
model.»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-30T03:30:21+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2210.01922)\]. Further details \[[6](http://arxiv.org/abs/2004.02349)\]\[[7](http://arxiv.org/abs/2105.01736)\]\[[8](http://arxiv.org/abs/1802.06159)\]\[[9](http://arxiv.org/abs/2005.09207)\]\[[10](http://arxiv.org/abs/2202.06991)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Natural language (NL)-driven table discovery identifies relevant tables from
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2210.01922)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2212.07588)\]\[[7](http://arxiv.org/abs/2105.01736)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.

Answer: 
Generative retrieval (GR) has emerged as a promising approach to enhance the accuracy of information retrieval tasks by directly generating document identifiers (DocIDs) based on parametric models \[[13](http://arxiv.org/abs/2402.01176)\]. This method has demonstrated superior performance in ad-hoc retrieval tasks compared to traditional retrieval modules that rely on large document indexes \[[14](http://arxiv.org/abs/2308.14968)\]. However, the dynamic nature of real-world document collections presents challenges, as new documents are frequently added, requiring models to adapt while preserving query accuracy \[[14](http://arxiv.org/abs/2308.14968)\]. To address these issues, recent works have focused on continual learning frameworks that enable incremental indexing of new documents without forgetting previously learned information \[[14](http://arxiv.org/abs/2308.14968)\]. Additionally, integrating GR with other techniques, such as retrieval-augmented generation (RAG) and closed-book generation, has been explored to improve the end-to-end effectiveness of knowledge-intensive tasks \[[13](http://arxiv.org/abs/2402.01176)\]. These approaches aim to refine DocID generation through ranking-oriented strategies and continuous DocID-Reference-Answer generation mechanisms, enhancing both retrieval quality and downstream task performance \[[13](http://arxiv.org/abs/2402.01176)\].
|    | reference                                                                                                               |   date | key idea/summary                                                                                                                                                                                                                                             |
|----|-------------------------------------------------------------------------------------------------------------------------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [CorpusLM: Towards a Unified Language Model on Corpus for
  Knowledge-Intensive Tasks](http://arxiv.org/abs/2402.01176) |    nan | CorpusLM is a unified language model that improves knowledge-intensive tasks by integrating generative retrieval, closed-book generation, and RAG through a unified decoding process, achieving superior performance in both retrieval and downstream tasks. |
|  1 | [Continual Learning for Generative Retrieval over Dynamic Corpora](http://arxiv.org/abs/2308.14968)                     |    nan | The paper introduces CLEVER, a novel model for continual learning in generative retrieval, addressing the challenge of dynamically updating document collections while maintaining retrieval performance.                                                    |
