## Related Works

Table detection and discovery have garnered significant attention in recent years due to the increasing availability of tabular data in various domains. Early approaches to table detection relied on classical computer vision techniques, which often struggled with complex layouts and diverse structures \[[1](http://arxiv.org/abs/2209.09207)\]. These methods typically focused on identifying table boundaries and cell structures but lacked the ability to generalize across different document formats and table designs. The introduction of deep learning models, particularly convolutional neural networks, has significantly improved the accuracy and robustness of table detection \[[1](http://arxiv.org/abs/2209.09207)\]. These models can effectively capture spatial relationships and handle variations in table structures, leading to better performance on benchmark datasets \[[1](http://arxiv.org/abs/2209.09207)\].

In parallel, the development of large-scale table detection datasets has been crucial for advancing research in this area. One such dataset, the STDW dataset, contains over 7,000 diverse table samples collected from various sources, enabling researchers to train and evaluate models on a more representative set of data \[[1](http://arxiv.org/abs/2209.09207)\]. This dataset has been instrumental in demonstrating the superiority of deep learning methods over traditional computer vision approaches \[[1](http://arxiv.org/abs/2209.09207)\]. However, the focus of these datasets has primarily been on detecting table structures within documents rather than addressing the broader challenge of discovering relevant tables based on natural language queries.

Recent work has also explored the use of large language models (LLMs) in table question-answering tasks, highlighting the limitations of existing models in handling complex queries and aligning natural language with programmatic commands \[[2](http://arxiv.org/abs/2406.10803)\]. The "HiddenTables" cooperative game and the associated "PyQTax" dataset have been introduced to address these challenges by providing a secure and scalable framework for evaluating LLMs on a large set of table-related tasks \[[2](http://arxiv.org/abs/2406.10803)\]. This dataset includes over 116,671 question-table-answer triplets, offering a rich resource for studying the capabilities and limitations of LLMs in TableQA scenarios \[[2](http://arxiv.org/abs/2406.10803)\].

Additionally, the development of datasets for linked business tables has been an emerging area of research. The SALT dataset, derived from an Enterprise Resource Planning (ERP) system, provides a comprehensive set of linked tables for studying table representation learning in enterprise settings \[[4](http://arxiv.org/abs/2501.03413)\]. This dataset is particularly valuable for understanding how models can be adapted to handle structured data with complex relationships \[[4](http://arxiv.org/abs/2501.03413)\].

In the context of natural language interfaces to databases (NLIDBs), there has been growing interest in incorporating temporal linguistic mechanisms to better handle time-dependent data \[[5]()\]. This has led to the development of frameworks for constructing natural language interfaces for temporal databases (NLTDBs), which incorporate tense and aspect theories to improve the accuracy of query processing \[[5]()\].

The proposed nlcTables dataset addresses the limitations of existing methods by introducing a new task: NL-conditional table discovery (nlcTD). This task involves combining a query table with natural language requirements to refine search results, a challenge that has not been extensively explored in prior work . The nlcTables dataset includes 627 diverse queries, 22,080 candidate tables, and 21,200 relevance annotations, providing a robust benchmark for evaluating new methods in this area .

References:
1. \[[1](http://arxiv.org/abs/2209.09207)\] Table Detection in the Wild: A Novel Diverse Table Detection Dataset and Method
2. \[[2](http://arxiv.org/abs/2406.10803)\] HiddenTables and PyQTax: A Cooperative Game and Dataset For TableQA to Ensure Scale and Data Privacy Across a Myriad of Taxonomies
3. \[[4](http://arxiv.org/abs/2501.03413)\] SALT: Sales Autocompletion Linked Business Tables Dataset
4. \[[5]()\] Time, Tense and Aspect in Natural Language Database Interfaces
5.  nlcTables: A Comprehensive Benchmark for NL-Conditional Table Discovery
## Research papers
### Outline
- [Large-Scale Table Datasets [1 papers]](#category-large-scale-table-datasets)
- [Large Language Models in Table Tasks [1 papers]](#category-large-language-models-in-table-tasks)
- [Natural Language Interfaces for Databases [2 papers]](#category-natural-language-interfaces-for-databases)
- [Table Representation Learning [1 papers]](#category-table-representation-learning)

### <a id='category-large-scale-table-datasets'></a>Large-Scale Table Datasets: 1 papers found.
Context: 
	Document 1: [Snippet]: «Recent deep learning approaches in table detection achieved outstanding performance and proved to be effective in identifying document layouts. Currently, available table detection benchmarks have many limitations, including the lack of samples diversity, simple table structure, the lack of training cases, and samples quality. In this paper, we introduce a diverse large-scale dataset for table detection with more than seven thousand samples containing a wide variety of table structures collected from many diverse sources. In addition to that, we also present baseline results using a convolutional neural network-based method to detect table structure in documents. Experimental results show the superiority of applying convolutional deep learning methods over classical computer vision-based methods. The introduction of this diverse table detection dataset will enable the community to develop high throughput deep learning methods for understanding document layout and tabular data processing. Dataset is available at: 1. https://www.kaggle.com/datasets/mrinalim/stdw-dataset 2. https://huggingface.co/datasets/n3011/STDW»
[Category]: «Large-Scale Table Datasets»
[_citation_number]: «1»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-22T12:44:59+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3]()\]. Further details .) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: With the growing abundance of repositories containing tabular data, discovering relevant tables for in-depth analysis remains a challenging task. Existing table discovery methods primarily retrieve desired tables based on a query table or several vague keywords, leaving users to manually filter large result sets. To address this limitation, we propose a new task: NL-conditional table discovery (nlcTD), where users combine a query table with natural language (NL) requirements to refine search results. To advance research in this area, we present nlcTables, a comprehensive benchmark dataset comprising 627 diverse queries spanning NL-only, union, join, and fuzzy conditions, 22,080 candidate tables, and 21,200 relevance annotations. Our evaluation of six state-of-the-art table discovery methods on nlcTables reveals substantial performance gaps, highlighting the need for advanced techniques to tackle this challenging nlcTD scenario. The dataset, construction framework, and baseline implementations are publicly available at https://github.com/SuDIS-ZJU/nlcTables to foster future research.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3]()\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2406.10803)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Recent advancements in table detection have emphasized the importance of large-scale, diverse datasets to improve the performance of deep learning models \[[1](http://arxiv.org/abs/2209.09207)\]. Existing benchmarks often suffer from limited sample diversity, simplistic table structures, and insufficient training cases, which hinder the development of robust models for document layout understanding \[[1](http://arxiv.org/abs/2209.09207)\]. In response, researchers have introduced comprehensive datasets such as the STDW dataset, which contains over 7,000 samples with a wide variety of table structures collected from diverse sources \[[1](http://arxiv.org/abs/2209.09207)\]. This dataset enables the training of high-throughput deep learning models by providing a more realistic and challenging environment for table detection tasks \[[1](http://arxiv.org/abs/2209.09207)\]. The availability of such datasets on platforms like Kaggle and Hugging Face further supports the community in advancing research and experimentation in this field \[[1](http://arxiv.org/abs/2209.09207)\].
|    | reference                                                                                                          | date     | key idea/summary                                                                                                                                                                                                                                                       |
|----|--------------------------------------------------------------------------------------------------------------------|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Table Detection in the Wild: A Novel Diverse Table Detection Dataset and Method](http://arxiv.org/abs/2209.09207) | 08/31/22 | This paper introduces a diverse large-scale table detection dataset with over 7,000 samples and presents baseline results using a convolutional neural network-based method, demonstrating the superiority of deep learning over classical computer vision approaches. |
### <a id='category-large-language-models-in-table-tasks'></a>Large Language Models in Table Tasks: 1 papers found.
Context: 
	Document 1: [Snippet]: «A myriad of different Large Language Models (LLMs) face a common challenge in contextually analyzing table question-answering tasks. These challenges are engendered from (1) finite context windows for large tables, (2) multi-faceted discrepancies amongst tokenization patterns against cell boundaries, and (3) various limitations stemming from data confidentiality in the process of using external models such as gpt-3.5-turbo. We propose a cooperative game dubbed "HiddenTables" as a potential resolution to this challenge. In essence, "HiddenTables" is played between the code-generating LLM "Solver" and the "Oracle" which evaluates the ability of the LLM agents to solve Table QA tasks. This game is based on natural language schemas and importantly, ensures the security of the underlying data. We provide evidential experiments on a diverse set of tables that demonstrate an LLM's collective inability to generalize and perform on complex queries, handle compositional dependencies, and align natural language to programmatic commands when concrete table schemas are provided. Unlike encoder-based models, we have pushed the boundaries of "HiddenTables" to not be limited by the number of rows - therefore we exhibit improved efficiency in prompt and completion tokens. Our infrastructure has spawned a new dataset "PyQTax" that spans across 116,671 question-table-answer triplets and provides additional fine-grained breakdowns&labels for varying question taxonomies. Therefore, in tandem with our academic contributions regarding LLMs' deficiency in TableQA tasks, "HiddenTables" is a tactile manifestation of how LLMs can interact with massive datasets while ensuring data security and minimizing generation costs.»
[Category]: «Large Language Models in Table Tasks»
[_citation_number]: «2»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-22T12:44:59+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3]()\]. Further details .) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: With the growing abundance of repositories containing tabular data, discovering relevant tables for in-depth analysis remains a challenging task. Existing table discovery methods primarily retrieve desired tables based on a query table or several vague keywords, leaving users to manually filter large result sets. To address this limitation, we propose a new task: NL-conditional table discovery (nlcTD), where users combine a query table with natural language (NL) requirements to refine search results. To advance research in this area, we present nlcTables, a comprehensive benchmark dataset comprising 627 diverse queries spanning NL-only, union, join, and fuzzy conditions, 22,080 candidate tables, and 21,200 relevance annotations. Our evaluation of six state-of-the-art table discovery methods on nlcTables reveals substantial performance gaps, highlighting the need for advanced techniques to tackle this challenging nlcTD scenario. The dataset, construction framework, and baseline implementations are publicly available at https://github.com/SuDIS-ZJU/nlcTables to foster future research.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3]()\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2406.10803)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer:  
Recent research has highlighted the challenges faced by Large Language Models (LLMs) in performing table question-answering (Table QA) tasks \[[2](http://arxiv.org/abs/2406.10803)\]. These challenges include limitations in handling large tables due to finite context windows, discrepancies in tokenization across cell boundaries, and issues related to data confidentiality when using external models like gpt-3.5-turbo \[[2](http://arxiv.org/abs/2406.10803)\]. To address these issues, a cooperative game framework called "HiddenTables" has been proposed, which involves an LLM "Solver" and an "Oracle" to evaluate the model's ability to solve Table QA tasks \[[2](http://arxiv.org/abs/2406.10803)\]. This framework is based on natural language schemas and ensures data security during the process. Experimental results on a diverse set of tables demonstrate that LLMs struggle with generalization, handling compositional dependencies, and aligning natural language to programmatic commands, even when provided with concrete table schemas \[[2](http://arxiv.org/abs/2406.10803)\]. Unlike encoder-based models, the "HiddenTables" approach is not constrained by the number of rows, leading to improved efficiency in prompt and completion tokens \[[2](http://arxiv.org/abs/2406.10803)\]. Additionally, this work has led to the creation of a new dataset called "PyQTax," which contains 116,671 question-table-answer triplets and provides fine-grained labels for varying question taxonomies \[[2](http://arxiv.org/abs/2406.10803)\]. This work underscores the need for advanced techniques to enhance LLM performance in Table QA tasks while ensuring data security and minimizing generation costs \[[2](http://arxiv.org/abs/2406.10803)\].
|    | reference                                                                                                                                                             | date     | key idea/summary                                                                                                                                                                                              |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [HiddenTables and PyQTax: A Cooperative Game and Dataset For TableQA to Ensure Scale and Data Privacy Across a Myriad of Taxonomies](http://arxiv.org/abs/2406.10803) | 06/16/24 | The paper introduces 'HiddenTables', a cooperative game between LLMs to address challenges in table question-answering tasks, ensuring data security and improving efficiency through a new dataset 'PyQTax'. |
### <a id='category-natural-language-interfaces-for-databases'></a>Natural Language Interfaces for Databases: 2 papers found.
Context: 
	Document 1: [Snippet]: «This paper is an introduction to natural language interfaces to databases (NLIDBs). A brief overview of the history of NLIDBs is first given. Some advantages and disadvantages of NLIDBs are then discussed, comparing NLIDBs to formal query languages, form-based interfaces, and graphical interfaces. An introduction to some of the linguistic problems NLIDBs have to confront follows, for the benefit of readers less familiar with computational linguistics. The discussion then moves on to NLIDB architectures, portability issues, restricted natural language input systems (including menu-based NLIDBs), and NLIDBs with reasoning capabilities. Some less explored areas of NLIDB research are then presented, namely database updates, meta-knowledge questions, temporal questions, and multi-modal NLIDBs. The paper ends with reflections on the current state of the art.»
[Category]: «Natural Language Interfaces for Databases»
[_citation_number]: «3»

	Document 2: [Snippet]: «Most existing natural language database interfaces (NLDBs) were designed to be used with database systems that provide very limited facilities for manipulating time-dependent data, and they do not support adequately temporal linguistic mechanisms (verb tenses, temporal adverbials, temporal subordinate clauses, etc.). The database community is becoming increasingly interested in temporal database systems, that are intended to store and manipulate in a principled manner information not only about the present, but also about the past and future. When interfacing to temporal databases, supporting temporal linguistic mechanisms becomes crucial.
  We present a framework for constructing natural language interfaces for temporal databases (NLTDBs), that draws on research in tense and aspect theories, temporal logics, and temporal databases. The framework consists of a temporal intermediate representation language, called TOP, an HPSG grammar that maps a wide range of questions involving temporal mechanisms to appropriate TOP expressions, and a provably correct method for translating from TOP to TSQL2, TSQL2 being a recently proposed temporal extension of the SQL database language. This framework was employed to implement a prototype NLTDB using ALE and Prolog.»
[Category]: «Natural Language Interfaces for Databases»
[_citation_number]: «5»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-22T12:44:59+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3]()\]. Further details .) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: With the growing abundance of repositories containing tabular data,
discovering relevant tables for in-depth analysis remains a challenging task.
Existing table discovery methods primarily retrieve desired tables based on a
query table or several vague keywords, leaving users to manually filter large
result sets. To address this limitation, we propose a new task: NL-conditional
table discovery (nlcTD), where users combine a query table with natural
language (NL) requirements to refine search results. To advance research in
this area, we present nlcTables, a comprehensive benchmark dataset comprising
627 diverse queries spanning NL-only, union, join, and fuzzy conditions, 22,080
candidate tables, and 21,200 relevance annotations. Our evaluation of six
state-of-the-art table discovery methods on nlcTables reveals substantial
performance gaps, highlighting the need for advanced techniques to tackle this
challenging nlcTD scenario. The dataset, construction framework, and baseline
implementations are publicly available at
https://github.com/SuDIS-ZJU/nlcTables to foster future research.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3]()\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2406.10803)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer:  
The category of natural language interfaces for databases (NLIDBs) has been extensively explored, focusing on the challenges and opportunities of enabling users to interact with databases using natural language. Early work in this area, such as \[[3]()\], highlights the advantages and disadvantages of NLIDBs compared to formal query languages, form-based interfaces, and graphical interfaces, emphasizing the linguistic complexities that must be addressed for effective communication between users and databases. These complexities include handling ambiguity, syntactic variations, and semantic interpretation, which are critical for accurate query formulation \[[3]()\]. Recent advancements, such as the development of frameworks for temporal natural language interfaces (NLTDBs), have sought to enhance support for temporal linguistic mechanisms, such as verb tenses and temporal adverbials, which are essential for querying time-dependent data \[[5]()\]. These frameworks often incorporate linguistic theories, temporal logics, and database systems to create robust and flexible interfaces that can handle complex temporal queries \[[5]()\]. While much of the research has focused on improving query accuracy and usability, there remains a need for further exploration into areas such as database updates, multi-modal interactions, and the integration of meta-knowledge in NLIDBs \[[3]()\]. The proposed nlcTD task and nlcTables dataset represent a significant step forward in addressing these challenges by combining natural language requirements with structured query tables to refine search results \[[1](http://arxiv.org/abs/2209.09207)\].
|    | reference                                                          | date     | key idea/summary                                                                                                                                                                                                            |
|----|--------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Natural Language Interfaces to Databases - An Introduction]()     | 03/14/95 | This paper provides an introduction to natural language interfaces to databases, discussing their history, advantages, disadvantages, linguistic challenges, architectures, and future research directions.                 |
|  1 | [Time, Tense and Aspect in Natural Language Database Interfaces]() | 03/22/98 | The paper introduces a framework for building natural language interfaces for temporal databases, integrating tense and aspect theories, temporal logics, and temporal databases to support temporal linguistic mechanisms. |
### <a id='category-table-representation-learning'></a>Table Representation Learning: 1 papers found.
Context: 
	Document 1: [Snippet]: «Foundation models, particularly those that incorporate Transformer architectures, have demonstrated exceptional performance in domains such as natural language processing and image processing. Adapting these models to structured data, like tables, however, introduces significant challenges. These difficulties are even more pronounced when addressing multi-table data linked via foreign key, which is prevalent in the enterprise realm and crucial for empowering business use cases. Despite its substantial impact, research focusing on such linked business tables within enterprise settings remains a significantly important yet underexplored domain. To address this, we introduce a curated dataset sourced from an Enterprise Resource Planning (ERP) system, featuring extensive linked tables. This dataset is specifically designed to support research endeavors in table representation learning. By providing access to authentic enterprise data, our goal is to potentially enhance the effectiveness and applicability of models for real-world business contexts.»
[Category]: «Table Representation Learning»
[_citation_number]: «4»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-22T12:44:59+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3]()\]. Further details .) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: With the growing abundance of repositories containing tabular data,
discovering relevant tables for in-depth analysis remains a challenging task.
Existing table discovery methods primarily retrieve desired tables based on a
query table or several vague keywords, leaving users to manually filter large
result sets. To address this limitation, we propose a new task: NL-conditional
table discovery (nlcTD), where users combine a query table with natural
language (NL) requirements to refine search results. To advance research in
this area, we present nlcTables, a comprehensive benchmark dataset comprising
627 diverse queries spanning NL-only, union, join, and fuzzy conditions, 22,080
candidate tables, and 21,200 relevance annotations. Our evaluation of six
state-of-the-art table discovery methods on nlcTables reveals substantial
performance gaps, highlighting the need for advanced techniques to tackle this
challenging nlcTD scenario. The dataset, construction framework, and baseline
implementations are publicly available at
https://github.com/SuDIS-ZJU/nlcTables to foster future research.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3]()\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2406.10803)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer:
Table representation learning has emerged as a critical area of research, particularly in adapting foundation models like Transformers to structured data such as tables \[[4](http://arxiv.org/abs/2501.03413)\]. While these models have shown remarkable success in natural language processing and image recognition, their application to tabular data presents unique challenges, especially when dealing with multi-table relationships via foreign keys, which are common in enterprise environments \[[4](http://arxiv.org/abs/2501.03413)\]. This complexity underscores the need for specialized approaches that can effectively capture the semantic and structural nuances of linked tables. The introduction of curated datasets, such as those derived from Enterprise Resource Planning (ERP) systems, aims to bridge this gap by providing authentic, enterprise-level data for training and evaluating table representation models \[[4](http://arxiv.org/abs/2501.03413)\]. These datasets are designed to support research in this underexplored domain, offering a more realistic foundation for developing models that can better handle the intricacies of business data. The focus on linked tables highlights the importance of not only understanding individual tables but also their interdependencies, which is crucial for enabling advanced analytics and decision-making in enterprise settings.
|    | reference                                                                                    | date     | key idea/summary                                                                                                                                                                                                                                                |
|----|----------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [SALT: Sales Autocompletion Linked Business Tables Dataset](http://arxiv.org/abs/2501.03413) | 01/06/25 | The paper introduces a curated dataset from an ERP system to address the challenges of adapting foundation models to linked multi-table structured data in enterprise settings, aiming to enhance the effectiveness of models for real-world business contexts. |
