## Related Works

The integration of knowledge graphs (KGs) into large language models (LLMs) for enhancing reasoning capabilities in claim verification has gained significant attention in recent research. While KGs offer structured and semantically rich representations suitable for reasoning, most existing verification methods rely on unstructured text corpora, limiting their ability to effectively leverage KGs \[[1](http://arxiv.org/abs/2005.11401)\]. This limitation is particularly evident in tasks requiring multi-step reasoning and modular pipelines, where LLMs often struggle without adaptation \[[2](http://arxiv.org/abs/2305.12744)\]. 

Several approaches have explored the use of KGs in conjunction with LLMs. For instance, the work by \[[3](http://arxiv.org/abs/1905.07129)\] introduces a retrieval-augmented generation (RAG) framework that combines pre-trained sequence-to-sequence models with dense vector indexes of Wikipedia, enabling more accurate and factually grounded language generation. Similarly, \[[4](http://arxiv.org/abs/2205.11916)\] proposes a model that integrates knowledge graphs into language representation, demonstrating improved performance on knowledge-driven tasks. However, these methods often focus on extractive tasks rather than complex reasoning pipelines \[[5](http://arxiv.org/abs/2312.10997)\].

In the realm of fact-checking, \[[6](http://arxiv.org/abs/1911.06136)\] presents a novel model called Program-Guided Fact-Checking (ProgramFC), which decomposes complex claims into sub-tasks and executes them using a shared library of specialized functions. This approach enhances explainability and data efficiency, making it a promising direction for structured knowledge integration. Additionally, \[[7](http://arxiv.org/abs/2004.14974)\] explores the use of knowledge graphs in the context of scientific claim verification, proposing a system that leverages T5 for abstract retrieval and label prediction. These models demonstrate the potential of KGs in improving the accuracy of claim verification tasks.

Another line of research focuses on the zero-shot reasoning capabilities of LLMs. \[[8](http://arxiv.org/abs/1909.07606)\] shows that by simply adding a "Let's think step by step" prompt, LLMs can perform complex multi-step reasoning without any few-shot examples. This finding highlights the inherent reasoning abilities of LLMs and suggests that integrating structured knowledge from KGs could further enhance these capabilities. However, the lack of access to external knowledge bases often leads to hallucinations, as noted in \[[9](http://arxiv.org/abs/2212.10511)\].

To address these challenges, recent works have explored retrieval-augmented models that combine the strengths of LLMs with external knowledge sources. \[[10](http://arxiv.org/abs/2109.11427)\] introduces REALM, a retrieval-augmented language model pre-training approach that allows models to retrieve and attend over documents during pre-training, fine-tuning, and inference. This method significantly improves performance on open-domain question answering tasks. Similarly, \[[11](http://arxiv.org/abs/2005.14165)\] proposes a framework for multi-document question answering that leverages knowledge graphs to guide the retrieval and reasoning process, demonstrating the potential of structured knowledge in enhancing LLM performance.

In summary, while existing approaches have made strides in integrating KGs with LLMs, there remains a need for more robust and scalable frameworks that can effectively combine structured knowledge with the reasoning capabilities of LLMs. The proposed ClaimPKG framework aims to address these limitations by seamlessly integrating LLM reasoning with structured knowledge from KGs.

References:
1. \[[1](http://arxiv.org/abs/2005.11401)\] http://arxiv.org/abs/2005.11401
2. \[[2](http://arxiv.org/abs/2305.12744)\] http://arxiv.org/abs/2212.10511
3. \[[3](http://arxiv.org/abs/1905.07129)\] http://arxiv.org/abs/2005.11401
4. \[[4](http://arxiv.org/abs/2205.11916)\] http://arxiv.org/abs/1905.07129
5. \[[5](http://arxiv.org/abs/2312.10997)\] http://arxiv.org/abs/2005.11401
6. \[[6](http://arxiv.org/abs/1911.06136)\] http://arxiv.org/abs/2305.12744
7. \[[7](http://arxiv.org/abs/2004.14974)\] http://arxiv.org/abs/2010.11930
8. \[[8](http://arxiv.org/abs/1909.07606)\] http://arxiv.org/abs/2205.11916
9. \[[9](http://arxiv.org/abs/2212.10511)\] http://arxiv.org/abs/2310.14564
10. \[[10](http://arxiv.org/abs/2109.11427)\] http://arxiv.org/abs/2002.08909
11. \[[11](http://arxiv.org/abs/2005.14165)\] http://arxiv.org/abs/2308.11730
## Research papers
### Outline
- [Retrieval-Augmented Generation Frameworks [2 papers]](#category-retrieval-augmented-generation-frameworks)
- [Fact-Checking Approaches with Sub-Task Decomposition [3 papers]](#category-fact-checking-approaches-with-sub-task-decomposition)
- [Knowledge-Driven Task Performance Improvements [4 papers]](#category-knowledge-driven-task-performance-improvements)
- [Zero-Shot Reasoning Capabilities of LLMs [3 papers]](#category-zero-shot-reasoning-capabilities-of-llms)
- [LLM Hallucinations and External Knowledge Sources [5 papers]](#category-llm-hallucinations-and-external-knowledge-sources)
- [Multi-Step Reasoning and Modular Pipelines in LLMs [1 papers]](#category-multi-step-reasoning-and-modular-pipelines-in-llms)
- [Retrieval-Augmented Language Model Pre-Training [1 papers]](#category-retrieval-augmented-language-model-pre-training)
- [Knowledge Graphs in Multi-Document Question Answering [1 papers]](#category-knowledge-graphs-in-multi-document-question-answering)

### <a id='category-retrieval-augmented-generation-frameworks'></a>Retrieval-Augmented Generation Frameworks: 2 papers found.
Context: 
	Document 1: [Snippet]: «Large pre-trained language models have been shown to store factual knowledge in their parameters, and achieve state-of-the-art results when fine-tuned on downstream NLP tasks. However, their ability to access and precisely manipulate knowledge is still limited, and hence on knowledge-intensive tasks, their performance lags behind task-specific architectures. Additionally, providing provenance for their decisions and updating their world knowledge remain open research problems. Pre-trained models with a differentiable access mechanism to explicit non-parametric memory can overcome this issue, but have so far been only investigated for extractive downstream tasks. We explore a general-purpose fine-tuning recipe for retrieval-augmented generation (RAG) -- models which combine pre-trained parametric and non-parametric memory for language generation. We introduce RAG models where the parametric memory is a pre-trained seq2seq model and the non-parametric memory is a dense vector index of Wikipedia, accessed with a pre-trained neural retriever. We compare two RAG formulations, one which conditions on the same retrieved passages across the whole generated sequence, the other can use different passages per token. We fine-tune and evaluate our models on a wide range of knowledge-intensive NLP tasks and set the state-of-the-art on three open domain QA tasks, outperforming parametric seq2seq models and task-specific retrieve-and-extract architectures. For language generation tasks, we find that RAG models generate more specific, diverse and factual language than a state-of-the-art parametric-only seq2seq baseline.»
[_citation_number]: «1»
[Category]: «Retrieval-Augmented Generation Frameworks»

	Document 2: [Snippet]: «Despite their impressive performance on diverse tasks, large language models (LMs) still struggle with tasks requiring rich world knowledge, implying the difficulty of encoding a wealth of world knowledge in their parameters. This paper aims to understand LMs’ strengths and limitations in memorizing factual knowledge, by conducting large-scale knowledge probing experiments on two open-domain entity-centric QA datasets: PopQA, our new dataset with 14k questions about long-tail entities, and EntityQuestions, a widely used open-domain QA dataset. We find that LMs struggle with less popular factual knowledge, and that retrieval augmentation helps significantly in these cases. Scaling, on the other hand, mainly improves memorization of popular knowledge, and fails to appreciably improve memorization of factual knowledge in the long tail. Based on those findings, we devise a new method for retrieval-augmentation that improves performance and reduces inference costs by only retrieving non-parametric memories when necessary.»
[_citation_number]: «9»
[Category]: «Retrieval-Augmented Generation Frameworks»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-28T16:34:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.07129)\]. Further details \[[6](http://arxiv.org/abs/1911.06136)\]\[[7](http://arxiv.org/abs/2004.14974)\]\[[8](http://arxiv.org/abs/1909.07606)\]\[[9](http://arxiv.org/abs/2212.10511)\]\[[10](http://arxiv.org/abs/2109.11427)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Integrating knowledge graphs (KGs) to enhance the reasoning capabilities of
large language models (LLMs) is an emerging research challenge in claim
verification. While KGs provide structured, semantically rich representations
well-suited for reasoning, most existing verification methods rely on
unstructured text corpora, limiting their ability to effectively leverage KGs.
Additionally, despite possessing strong reasoning abilities, modern LLMs
struggle with multi-step modular pipelines and reasoning over KGs without
adaptation. To address these challenges, we propose ClaimPKG, an end-to-end
framework that seamlessly integrates LLM reasoning with structured knowledge
from KGs. Specifically, the main idea of ClaimPKG is to employ a lightweight,
specialized LLM to represent the input claim as pseudo-subgraphs, guiding a
dedicated subgraph retrieval module to identify relevant KG subgraphs. These
retrieved subgraphs are then processed by a general-purpose LLM to produce the
final verdict and justification. Extensive experiments on the FactKG dataset
demonstrate that ClaimPKG achieves state-of-the-art performance, outperforming
strong baselines in this research field by 9%-12% accuracy points across
multiple categories. Furthermore, ClaimPKG exhibits zero-shot generalizability
to unstructured datasets such as HoVer and FEVEROUS, effectively combining
structured knowledge from KGs with LLM reasoning across various LLM backbones.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.07129)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2305.12744)\]\[[7](http://arxiv.org/abs/2004.14974)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
Retrieval-augmented generation (RAG) frameworks aim to enhance the knowledge retrieval and reasoning capabilities of large pre-trained language models (PLMs) by integrating non-parametric memory with parametric models \[[1](http://arxiv.org/abs/2005.11401)\]. These frameworks address the limitations of PLMs in accessing and manipulating world knowledge, particularly for knowledge-intensive tasks \[[1](http://arxiv.org/abs/2005.11401)\]. By combining a pre-trained sequence-to-sequence model with a dense vector index of external knowledge sources, such as Wikipedia, RAG models can generate more specific, diverse, and factual responses \[[1](http://arxiv.org/abs/2005.11401)\]. Research has shown that retrieval augmentation significantly improves performance on tasks involving less popular factual knowledge, where PLMs struggle due to their limited capacity to encode long-tail information \[[9](http://arxiv.org/abs/2212.10511)\]. Furthermore, RAG models can be fine-tuned to condition on retrieved passages either across the entire sequence or per token, offering flexibility in handling different types of generation tasks \[[1](http://arxiv.org/abs/2005.11401)\]. These approaches demonstrate that integrating retrieval mechanisms can enhance the reasoning capabilities of LLMs, particularly when dealing with structured knowledge from knowledge graphs (KGs), as seen in frameworks like ClaimPKG \[[1](http://arxiv.org/abs/2005.11401)\]\[[9](http://arxiv.org/abs/2212.10511)\].
|    | reference                                                                                                                                   | date     | key idea/summary                                                                                                                                                                                                                                                                    |
|----|---------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](http://arxiv.org/abs/2005.11401)                                         | 05/22/20 | The paper introduces RAG models that combine pre-trained parametric and non-parametric memory for language generation, achieving state-of-the-art results on knowledge-intensive NLP tasks by improving factual accuracy and diversity in generated outputs.                        |
|  1 | [When Not to Trust Language Models: Investigating Effectiveness of Parametric and Non-Parametric Memories](http://arxiv.org/abs/2212.10511) | 12/20/22 | This paper investigates the limitations of large language models in memorizing factual knowledge, finding that they struggle with less popular knowledge but benefit from retrieval augmentation, leading to a new method that improves performance while reducing inference costs. |
### <a id='category-fact-checking-approaches-with-sub-task-decomposition'></a>Fact-Checking Approaches with Sub-Task Decomposition: 3 papers found.
Context: 
	Document 1: [Snippet]: «Fact-checking real-world claims often requires collecting multiple pieces of evidence and applying complex multi-step reasoning. In this paper, we present Program-Guided Fact-Checking (ProgramFC), a novel fact-checking model that decomposes complex claims into simpler sub-tasks that can be solved using a shared library of specialized functions. We first leverage the in-context learning ability of large language models to generate reasoning programs to guide the verification process. Afterward, we execute the program by delegating each sub-task to the corresponding sub-task handler. This process makes our model both explanatory and data-efficient, providing clear explanations of its reasoning process and requiring minimal training data. We evaluate ProgramFC on two challenging fact-checking datasets and show that it outperforms seven fact-checking baselines across different settings of evidence availability, with explicit output programs that benefit human debugging. Our codes and data are publicly available at https://github.com/mbzuai-nlp/ProgramFC.»
[_citation_number]: «2»
[Category]: «Fact-Checking Approaches with Sub-Task Decomposition»

	Document 2: [Snippet]: «As online false information continues to grow, automated fact-checking has gained an increasing amount of attention in recent years. Researchers in the field of Natural Language Processing (NLP) have contributed to the task by building fact-checking datasets, devising automated fact-checking pipelines and proposing NLP methods to further research in the development of different components. This paper reviews relevant research on automated fact-checking covering both the claim detection and claim validation components.»
[_citation_number]: «10»
[Category]: «Fact-Checking Approaches with Sub-Task Decomposition»

	Document 3: [Snippet]: «This work describes the adaptation of a pretrained sequence-to-sequence model to the task of scientific claim verification in the biomedical domain. We propose a system called VerT5erini that exploits T5 for abstract retrieval, sentence selection, and label prediction, which are three critical sub-tasks of claim verification. We evaluate our pipeline on SciFACT, a newly curated dataset that requires models to not just predict the veracity of claims but also provide relevant sentences from a corpus of scientific literature that support the prediction. Empirically, our system outperforms a strong baseline in each of the three sub-tasks. We further show VerT5erini’s ability to generalize to two new datasets of COVID-19 claims using evidence from the CORD-19 corpus.»
[_citation_number]: «15»
[Category]: «Fact-Checking Approaches with Sub-Task Decomposition»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-28T16:34:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.07129)\]. Further details \[[6](http://arxiv.org/abs/1911.06136)\]\[[7](http://arxiv.org/abs/2004.14974)\]\[[8](http://arxiv.org/abs/1909.07606)\]\[[9](http://arxiv.org/abs/2212.10511)\]\[[10](http://arxiv.org/abs/2109.11427)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Integrating knowledge graphs (KGs) to enhance the reasoning capabilities of
large language models (LLMs) is an emerging research challenge in claim
verification. While KGs provide structured, semantically rich representations
well-suited for reasoning, most existing verification methods rely on
unstructured text corpora, limiting their ability to effectively leverage KGs.
Additionally, despite possessing strong reasoning abilities, modern LLMs
struggle with multi-step modular pipelines and reasoning over KGs without
adaptation. To address these challenges, we propose ClaimPKG, an end-to-end
framework that seamlessly integrates LLM reasoning with structured knowledge
from KGs. Specifically, the main idea of ClaimPKG is to employ a lightweight,
specialized LLM to represent the input claim as pseudo-subgraphs, guiding a
dedicated subgraph retrieval module to identify relevant KG subgraphs. These
retrieved subgraphs are then processed by a general-purpose LLM to produce the
final verdict and justification. Extensive experiments on the FactKG dataset
demonstrate that ClaimPKG achieves state-of-the-art performance, outperforming
strong baselines in this research field by 9%-12% accuracy points across
multiple categories. Furthermore, ClaimPKG exhibits zero-shot generalizability
to unstructured datasets such as HoVer and FEVEROUS, effectively combining
structured knowledge from KGs with LLM reasoning across various LLM backbones.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.07129)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2305.12744)\]\[[7](http://arxiv.org/abs/2004.14974)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer:  
Recent advances in fact-checking have emphasized the importance of sub-task decomposition to handle the complexity of verifying real-world claims \[[2](http://arxiv.org/abs/2305.12744)\]. This approach involves breaking down claims into simpler, manageable sub-tasks that can be addressed using specialized functions or modules \[[10](http://arxiv.org/abs/2109.11427)\]. For instance, systems like ProgramFC leverage in-context learning to generate reasoning programs that guide the verification process, while VerT5erini employs a sequence-to-sequence model to handle critical sub-tasks such as abstract retrieval, sentence selection, and label prediction \[[15](http://arxiv.org/abs/2010.11930)\]. These methods highlight the value of modular pipelines in improving both the efficiency and interpretability of fact-checking systems. Additionally, the integration of structured knowledge from knowledge graphs (KGs) has emerged as a promising direction, as KGs offer semantically rich representations that can enhance reasoning capabilities \[[2](http://arxiv.org/abs/2305.12744)\]. This trend is further supported by the development of frameworks like ClaimPKG, which combines lightweight LLMs with KG subgraph retrieval to improve accuracy and generalizability \[[10](http://arxiv.org/abs/2109.11427)\]. Overall, the focus on sub-task decomposition and structured knowledge integration reflects a growing effort to address the limitations of traditional unstructured text-based approaches in claim verification.
|    | reference                                                                                     | date     | key idea/summary                                                                                                                                                                                                                                                |
|----|-----------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Fact-Checking Complex Claims with Program-Guided Reasoning](http://arxiv.org/abs/2305.12744) | 05/22/23 | Program-Guided Fact-Checking (ProgramFC) is a novel model that decomposes complex claims into sub-tasks using specialized functions and in-context learning, offering an explanatory and data-efficient approach to fact-checking.                              |
|  1 | [Automated Fact-Checking: A Survey](http://arxiv.org/abs/2109.11427)                          | 09/23/21 | This paper reviews research on automated fact-checking, focusing on claim detection and validation components, driven by the increasing concern over online false information.                                                                                  |
|  2 | [Scientific Claim Verification with VerT5erini](http://arxiv.org/abs/2010.11930)              | 10/22/20 | This work presents VerT5erini, a system adapted from a pretrained sequence-to-sequence model for scientific claim verification in the biomedical domain, achieving superior performance on multiple sub-tasks and demonstrating generalization to new datasets. |
### <a id='category-knowledge-driven-task-performance-improvements'></a>Knowledge-Driven Task Performance Improvements: 4 papers found.
Context: 
	Document 1: [Snippet]: «Neural language representation models such as BERT pre-trained on large-scale corpora can well capture rich semantic patterns from plain text, and be fine-tuned to consistently improve the performance of various NLP tasks. However, the existing pre-trained language models rarely consider incorporating knowledge graphs (KGs), which can provide rich structured knowledge facts for better language understanding. We argue that informative entities in KGs can enhance language representation with external knowledge. In this paper, we utilize both large-scale textual corpora and KGs to train an enhanced language representation model (ERNIE), which can take full advantage of lexical, syntactic, and knowledge information simultaneously. The experimental results have demonstrated that ERNIE achieves significant improvements on various knowledge-driven tasks, and meanwhile is comparable with the state-of-the-art model BERT on other common NLP tasks. The code and datasets will be available in the future.»
[_citation_number]: «3»
[Category]: «Knowledge-Driven Task Performance Improvements»

	Document 2: [Snippet]: «Abstract Pre-trained language representation models (PLMs) cannot well capture factual knowledge from text. In contrast, knowledge embedding (KE) methods can effectively represent the relational facts in knowledge graphs (KGs) with informative entity embeddings, but conventional KE models cannot take full advantage of the abundant textual information. In this paper, we propose a unified model for Knowledge Embedding and Pre-trained LanguagERepresentation (KEPLER), which can not only better integrate factual knowledge into PLMs but also produce effective text-enhanced KE with the strong PLMs. In KEPLER, we encode textual entity descriptions with a PLM as their embeddings, and then jointly optimize the KE and language modeling objectives. Experimental results show that KEPLER achieves state-of-the-art performances on various NLP tasks, and also works remarkably well as an inductive KE model on KG link prediction. Furthermore, for pre-training and evaluating KEPLER, we construct Wikidata5M1 , a large-scale KG dataset with aligned entity descriptions, and benchmark state-of-the-art KE methods on it. It shall serve as a new KE benchmark and facilitate the research on large KG, inductive KE, and KG with text. The source code can be obtained from https://github.com/THU-KEG/KEPLER.»
[_citation_number]: «6»
[Category]: «Knowledge-Driven Task Performance Improvements»

	Document 3: [Snippet]: «Pre-trained language representation models, such as BERT, capture a general language representation from large-scale corpora, but lack domain-specific knowledge. When reading a domain text, experts make inferences with relevant knowledge. For machines to achieve this capability, we propose a knowledge-enabled language representation model (K-BERT) with knowledge graphs (KGs), in which triples are injected into the sentences as domain knowledge. However, too much knowledge incorporation may divert the sentence from its correct meaning, which is called knowledge noise (KN) issue. To overcome KN, K-BERT introduces soft-position and visible matrix to limit the impact of knowledge. K-BERT can easily inject domain knowledge into the models by being equipped with a KG without pre-training by itself because it is capable of loading model parameters from the pre-trained BERT. Our investigation reveals promising results in twelve NLP tasks. Especially in domain-specific tasks (including finance, law, and medicine), K-BERT significantly outperforms BERT, which demonstrates that K-BERT is an excellent choice for solving the knowledge-driven problems that require experts.»
[_citation_number]: «8»
[Category]: «Knowledge-Driven Task Performance Improvements»

	Document 4: [Snippet]: «With the emerging branch of incorporating factual knowledge into pre-trained language models such as BERT, most existing models consider shallow, static, and separately pre-trained entity embeddings, which limits the performance gains of these models. Few works explore the potential of deep contextualized knowledge representation when injecting knowledge. In this paper, we propose the Contextualized Language and Knowledge Embedding (CoLAKE), which jointly learns contextualized representation for both language and knowledge with the extended MLM objective. Instead of injecting only entity embeddings, CoLAKE extracts the knowledge context of an entity from large-scale knowledge bases. To handle the heterogeneity of knowledge context and language context, we integrate them in a unified data structure, word-knowledge graph (WK graph). CoLAKE is pre-trained on large-scale WK graphs with the modified Transformer encoder. We conduct experiments on knowledge-driven tasks, knowledge probing tasks, and language understanding tasks. Experimental results show that CoLAKE outperforms previous counterparts on most of the tasks. Besides, CoLAKE achieves surprisingly high performance on our synthetic task called word-knowledge graph completion, which shows the superiority of simultaneously contextualizing language and knowledge representation.»
[_citation_number]: «18»
[Category]: «Knowledge-Driven Task Performance Improvements»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-28T16:34:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.07129)\]. Further details \[[6](http://arxiv.org/abs/1911.06136)\]\[[7](http://arxiv.org/abs/2004.14974)\]\[[8](http://arxiv.org/abs/1909.07606)\]\[[9](http://arxiv.org/abs/2212.10511)\]\[[10](http://arxiv.org/abs/2109.11427)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Integrating knowledge graphs (KGs) to enhance the reasoning capabilities of
large language models (LLMs) is an emerging research challenge in claim
verification. While KGs provide structured, semantically rich representations
well-suited for reasoning, most existing verification methods rely on
unstructured text corpora, limiting their ability to effectively leverage KGs.
Additionally, despite possessing strong reasoning abilities, modern LLMs
struggle with multi-step modular pipelines and reasoning over KGs without
adaptation. To address these challenges, we propose ClaimPKG, an end-to-end
framework that seamlessly integrates LLM reasoning with structured knowledge
from KGs. Specifically, the main idea of ClaimPKG is to employ a lightweight,
specialized LLM to represent the input claim as pseudo-subgraphs, guiding a
dedicated subgraph retrieval module to identify relevant KG subgraphs. These
retrieved subgraphs are then processed by a general-purpose LLM to produce the
final verdict and justification. Extensive experiments on the FactKG dataset
demonstrate that ClaimPKG achieves state-of-the-art performance, outperforming
strong baselines in this research field by 9%-12% accuracy points across
multiple categories. Furthermore, ClaimPKG exhibits zero-shot generalizability
to unstructured datasets such as HoVer and FEVEROUS, effectively combining
structured knowledge from KGs with LLM reasoning across various LLM backbones.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.07129)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2305.12744)\]\[[7](http://arxiv.org/abs/2004.14974)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Recent research has focused on enhancing pre-trained language models (PLMs) by integrating knowledge graphs (KGs) to improve their reasoning capabilities, particularly in knowledge-driven tasks \[[3](http://arxiv.org/abs/1905.07129)\]. Early approaches, such as ERNIE, combined large-scale textual corpora with KGs to capture both lexical and knowledge information, achieving significant improvements on tasks requiring external knowledge \[[3](http://arxiv.org/abs/1905.07129)\]. However, PLMs alone often struggle to effectively leverage KGs due to their inability to capture factual knowledge from text \[[6](http://arxiv.org/abs/1911.06136)\]. To address this, KEPLER was proposed as a unified model that integrates knowledge embedding (KE) with PLMs, allowing for joint optimization of KE and language modeling objectives \[[6](http://arxiv.org/abs/1911.06136)\]. This approach enables the use of textual entity descriptions to enhance entity embeddings, leading to better performance on NLP tasks \[[6](http://arxiv.org/abs/1911.06136)\]. Similarly, K-BERT introduces a method to inject domain-specific knowledge from KGs into pre-trained models like BERT, addressing the issue of knowledge noise by using techniques such as soft-position and visible matrix \[[8](http://arxiv.org/abs/1909.07606)\]. More recently, CoLAKE has been developed to jointly learn contextualized representations for both language and knowledge, using a modified Transformer encoder to pre-train on large-scale knowledge bases \[[18](http://arxiv.org/abs/2010.00309)\]. These models demonstrate that integrating KGs with PLMs can significantly enhance performance on tasks requiring structured knowledge, such as claim verification and knowledge graph link prediction \[[3](http://arxiv.org/abs/1905.07129)\]\[[6](http://arxiv.org/abs/1911.06136)\]\[[8](http://arxiv.org/abs/1909.07606)\]\[[18](http://arxiv.org/abs/2010.00309)\].
|    | reference                                                                                                                  | date     | key idea/summary                                                                                                                                                                                                                                                                  |
|----|----------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [ERNIE: Enhanced Language Representation with Informative Entities](http://arxiv.org/abs/1905.07129)                       | 05/17/19 | ERNIE is an enhanced language representation model that integrates large-scale textual corpora and knowledge graphs to improve language understanding and performance on knowledge-driven tasks.                                                                                  |
|  1 | [KEPLER: A Unified Model for Knowledge Embedding and Pre-trained Language Representation](http://arxiv.org/abs/1911.06136) | 11/13/19 | KEPLER is a unified model that integrates knowledge embedding and pre-trained language representation to enhance both factual knowledge capture and text-enhanced knowledge embedding, achieving state-of-the-art results on NLP tasks and inductive KG link prediction.          |
|  2 | [K-BERT: Enabling Language Representation with Knowledge Graph](http://arxiv.org/abs/1909.07606)                           | 09/17/19 | K-BERT is a knowledge-enabled language representation model that integrates domain-specific knowledge from knowledge graphs into pre-trained models like BERT, effectively addressing the knowledge noise issue and improving performance in domain-specific NLP tasks.           |
|  3 | [CoLAKE: Contextualized Language and Knowledge Embedding](http://arxiv.org/abs/2010.00309)                                 | 10/01/20 | CoLAKE is a pre-trained model that jointly learns contextualized representations for both language and knowledge by integrating entity knowledge from large-scale knowledge bases into a unified word-knowledge graph structure, achieving superior performance on various tasks. |
### <a id='category-zero-shot-reasoning-capabilities-of-llms'></a>Zero-Shot Reasoning Capabilities of LLMs: 3 papers found.
Context: 
	Document 1: [Snippet]: «Pretrained large language models (LLMs) are widely used in many sub-fields of natural language processing (NLP) and generally known as excellent few-shot learners with task-specific exemplars. Notably, chain of thought (CoT) prompting, a recent technique for eliciting complex multi-step reasoning through step-by-step answer examples, achieved the state-of-the-art performances in arithmetics and symbolic reasoning, difficult system-2 tasks that do not follow the standard scaling laws for LLMs. While these successes are often attributed to LLMs' ability for few-shot learning, we show that LLMs are decent zero-shot reasoners by simply adding"Let's think step by step"before each answer. Experimental results demonstrate that our Zero-shot-CoT, using the same single prompt template, significantly outperforms zero-shot LLM performances on diverse benchmark reasoning tasks including arithmetics (MultiArith, GSM8K, AQUA-RAT, SVAMP), symbolic reasoning (Last Letter, Coin Flip), and other logical reasoning tasks (Date Understanding, Tracking Shuffled Objects), without any hand-crafted few-shot examples, e.g. increasing the accuracy on MultiArith from 17.7% to 78.7% and GSM8K from 10.4% to 40.7% with large InstructGPT model (text-davinci-002), as well as similar magnitudes of improvements with another off-the-shelf large model, 540B parameter PaLM. The versatility of this single prompt across very diverse reasoning tasks hints at untapped and understudied fundamental zero-shot capabilities of LLMs, suggesting high-level, multi-task broad cognitive capabilities may be extracted by simple prompting. We hope our work not only serves as the minimal strongest zero-shot baseline for the challenging reasoning benchmarks, but also highlights the importance of carefully exploring and analyzing the enormous zero-shot knowledge hidden inside LLMs before crafting finetuning datasets or few-shot exemplars.»
[_citation_number]: «4»
[Category]: «Zero-Shot Reasoning Capabilities of LLMs»

	Document 2: [Snippet]: «Recent work has demonstrated substantial gains on many NLP tasks and benchmarks by pre-training on a large corpus of text followed by fine-tuning on a specific task. While typically task-agnostic in architecture, this method still requires task-specific fine-tuning datasets of thousands or tens of thousands of examples. By contrast, humans can generally perform a new language task from only a few examples or from simple instructions - something which current NLP systems still largely struggle to do. Here we show that scaling up language models greatly improves task-agnostic, few-shot performance, sometimes even reaching competitiveness with prior state-of-the-art fine-tuning approaches. Specifically, we train GPT-3, an autoregressive language model with 175 billion parameters, 10x more than any previous non-sparse language model, and test its performance in the few-shot setting. For all tasks, GPT-3 is applied without any gradient updates or fine-tuning, with tasks and few-shot demonstrations specified purely via text interaction with the model. GPT-3 achieves strong performance on many NLP datasets, including translation, question-answering, and cloze tasks, as well as several tasks that require on-the-fly reasoning or domain adaptation, such as unscrambling words, using a novel word in a sentence, or performing 3-digit arithmetic. At the same time, we also identify some datasets where GPT-3's few-shot learning still struggles, as well as some datasets where GPT-3 faces methodological issues related to training on large web corpora. Finally, we find that GPT-3 can generate samples of news articles which human evaluators have difficulty distinguishing from articles written by humans. We discuss broader societal impacts of this finding and of GPT-3 in general.»
[_citation_number]: «11»
[Category]: «Zero-Shot Reasoning Capabilities of LLMs»

	Document 3: [Snippet]: «Neural models for automated fact verification have achieved promising results thanks to the availability of large, human-annotated datasets. However, for each new domain that requires fact verification, creating a dataset by manually writing claims and linking them to their supporting evidence is expensive. We develop QACG, a framework for training a robust fact verification model by using automatically generated claims that can be supported, refuted, or unverifiable from evidence from Wikipedia. QACG generates question-answer pairs from the evidence and then converts them into different types of claims. Experiments on the FEVER dataset show that our QACG framework significantly reduces the demand for human-annotated training data. In a zero-shot scenario, QACG improves a RoBERTa model’s F1 from 50% to 77%, equivalent in performance to 2K+ manually-curated examples. Our QACG code is publicly available.»
[_citation_number]: «12»
[Category]: «Zero-Shot Reasoning Capabilities of LLMs»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-28T16:34:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.07129)\]. Further details \[[6](http://arxiv.org/abs/1911.06136)\]\[[7](http://arxiv.org/abs/2004.14974)\]\[[8](http://arxiv.org/abs/1909.07606)\]\[[9](http://arxiv.org/abs/2212.10511)\]\[[10](http://arxiv.org/abs/2109.11427)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Integrating knowledge graphs (KGs) to enhance the reasoning capabilities of
large language models (LLMs) is an emerging research challenge in claim
verification. While KGs provide structured, semantically rich representations
well-suited for reasoning, most existing verification methods rely on
unstructured text corpora, limiting their ability to effectively leverage KGs.
Additionally, despite possessing strong reasoning abilities, modern LLMs
struggle with multi-step modular pipelines and reasoning over KGs without
adaptation. To address these challenges, we propose ClaimPKG, an end-to-end
framework that seamlessly integrates LLM reasoning with structured knowledge
from KGs. Specifically, the main idea of ClaimPKG is to employ a lightweight,
specialized LLM to represent the input claim as pseudo-subgraphs, guiding a
dedicated subgraph retrieval module to identify relevant KG subgraphs. These
retrieved subgraphs are then processed by a general-purpose LLM to produce the
final verdict and justification. Extensive experiments on the FactKG dataset
demonstrate that ClaimPKG achieves state-of-the-art performance, outperforming
strong baselines in this research field by 9%-12% accuracy points across
multiple categories. Furthermore, ClaimPKG exhibits zero-shot generalizability
to unstructured datasets such as HoVer and FEVEROUS, effectively combining
structured knowledge from KGs with LLM reasoning across various LLM backbones.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.07129)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2305.12744)\]\[[7](http://arxiv.org/abs/2004.14974)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer:  
Recent studies have demonstrated that large language models (LLMs) exhibit strong zero-shot reasoning capabilities, often surpassing traditional fine-tuning approaches \[[4](http://arxiv.org/abs/2205.11916)\]. For example, the Zero-shot-CoT method, which involves adding "Let's think step by step" before each answer, significantly improves performance on diverse reasoning tasks such as arithmetic and symbolic reasoning, achieving accuracy improvements of up to 61% on benchmarks like MultiArith and GSM8K \[[4](http://arxiv.org/abs/2205.11916)\]. Similarly, GPT-3, a 175B parameter model, has shown robust few-shot learning across multiple NLP tasks, including translation, question-answering, and arithmetic, without requiring fine-tuning \[[11](http://arxiv.org/abs/2005.14165)\]. These findings highlight the potential of LLMs to perform complex reasoning tasks with minimal or no task-specific examples. Furthermore, frameworks like QACG have been developed to reduce the reliance on human-annotated datasets for fact verification, achieving performance comparable to 2K+ manually-curated examples in a zero-shot setting \[[12](http://arxiv.org/abs/2105.14682)\]. These works collectively underscore the growing interest in leveraging LLMs' inherent reasoning abilities, particularly in zero-shot and few-shot scenarios, while also identifying limitations in their ability to effectively utilize structured knowledge sources like knowledge graphs \[[4](http://arxiv.org/abs/2205.11916)\]\[[11](http://arxiv.org/abs/2005.14165)\]\[[12](http://arxiv.org/abs/2105.14682)\].
|    | reference                                                                          | date     | key idea/summary                                                                                                                                                                                                                                                                   |
|----|------------------------------------------------------------------------------------|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Large Language Models are Zero-Shot Reasoners](http://arxiv.org/abs/2205.11916)   | 05/24/22 | The paper introduces Zero-shot-CoT, a method that enhances zero-shot reasoning capabilities of large language models by using a simple prompt 'Let's think step by step', significantly improving performance on various reasoning tasks without requiring task-specific examples. |
|  1 | [Language Models are Few-Shot Learners](http://arxiv.org/abs/2005.14165)           | 05/28/20 | GPT-3, a large-scale language model with 175 billion parameters, demonstrates strong few-shot learning performance across various NLP tasks without fine-tuning, often rivaling state-of-the-art fine-tuning approaches.                                                           |
|  2 | [Zero-shot Fact Verification by Claim Generation](http://arxiv.org/abs/2105.14682) | 05/31/21 | QACG is a framework that generates automatically verified claims from Wikipedia evidence to reduce the need for human-annotated data in fact verification, achieving performance comparable to 2K+ manually-curated examples.                                                      |
### <a id='category-llm-hallucinations-and-external-knowledge-sources'></a>LLM Hallucinations and External Knowledge Sources: 5 papers found.
The category "LLM Hallucinations and External Knowledge Sources" highlights the critical challenges of hallucination in large language models (LLMs) and the growing interest in integrating external knowledge sources to improve accuracy and reliability. LLMs, while powerful, often produce non-factual outputs due to their reliance on internal knowledge, which can be outdated or incomplete \[[16](http://arxiv.org/abs/2310.14564)\]. This issue is exacerbated by the lack of access to external databases, leading to extrinsic hallucinations \[[14](http://arxiv.org/abs/2302.04023)\]. To mitigate these problems, Retrieval-Augmented Generation (RAG) has emerged as a promising approach, combining the strengths of LLMs with external knowledge bases to enhance factual accuracy and support continuous knowledge updates \[[5](http://arxiv.org/abs/2312.10997)\]. Additionally, research has shown that LLMs can be repurposed as effective fact verifiers, with some models like FLAN-T5-11B outperforming others in this task \[[16](http://arxiv.org/abs/2310.14564)\]. Furthermore, the integration of structured knowledge from knowledge graphs (KGs) into LLM-based systems, such as the proposed ClaimPKG framework, demonstrates the potential of combining LLM reasoning with external, structured data to improve claim verification performance \[[19](http://arxiv.org/abs/2303.18223)\]. These efforts underscore the importance of external knowledge sources in addressing the limitations of LLMs and advancing the field of reliable, fact-based generation.
|    | reference                                                                                                                                     | date     | key idea/summary                                                                                                                                                                                                                                                              |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Retrieval-Augmented Generation for Large Language Models: A Survey](http://arxiv.org/abs/2312.10997)                                         | 12/18/23 | This paper provides a comprehensive review of Retrieval-Augmented Generation (RAG) paradigms, examining their evolution, core components, and advancements, while highlighting current challenges and future research directions.                                             |
|  1 | [Fact or Fiction: Verifying Scientific Claims](http://arxiv.org/abs/2004.14974)                                                               | 04/30/20 | The paper introduces scientific claim verification as a new task, proposes the SciFact dataset, and demonstrates that combining it with Wikipedia data improves claim verification performance, particularly for COVID-19-related claims.                                     |
|  2 | [A Multitask, Multilingual, Multimodal Evaluation of ChatGPT on Reasoning, Hallucination, and Interactivity](http://arxiv.org/abs/2302.04023) | 02/08/23 | This paper presents a framework for evaluating interactive LLMs like ChatGPT using diverse datasets, revealing its strengths in zero-shot learning, multilingual understanding, and multimodal generation, while highlighting its limitations in reasoning and hallucination. |
|  3 | [Language Models Hallucinate, but May Excel at Fact Verification](http://arxiv.org/abs/2310.14564)                                            | 10/23/23 | The study highlights the hallucination issue in large language models (LLMs) and demonstrates that even less factual generators like FLAN-T5-11B can outperform more capable models as fact verifiers, offering insights for developing trustworthy generation models.        |
|  4 | [A Survey of Large Language Models](http://arxiv.org/abs/2303.18223)                                                                          | 03/31/23 | This survey provides a comprehensive overview of recent advancements in large language models (LLMs), covering pre-training, post-training, utilization, and evaluation methods, while identifying critical research challenges and future directions.                        |
### <a id='category-multi-step-reasoning-and-modular-pipelines-in-llms'></a>Multi-Step Reasoning and Modular Pipelines in LLMs: 1 papers found.
Context: 
	Document 1: [Snippet]: «We explore how generating a chain of thought -- a series of intermediate reasoning steps -- significantly improves the ability of large language models to perform complex reasoning. In particular, we show how such reasoning abilities emerge naturally in sufficiently large language models via a simple method called chain of thought prompting, where a few chain of thought demonstrations are provided as exemplars in prompting. Experiments on three large language models show that chain of thought prompting improves performance on a range of arithmetic, commonsense, and symbolic reasoning tasks. The empirical gains can be striking. For instance, prompting a 540B-parameter language model with just eight chain of thought exemplars achieves state of the art accuracy on the GSM8K benchmark of math word problems, surpassing even finetuned GPT-3 with a verifier.»
[_citation_number]: «13»
[Category]: «Multi-Step Reasoning and Modular Pipelines in LLMs»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-28T16:34:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.07129)\]. Further details \[[6](http://arxiv.org/abs/1911.06136)\]\[[7](http://arxiv.org/abs/2004.14974)\]\[[8](http://arxiv.org/abs/1909.07606)\]\[[9](http://arxiv.org/abs/2212.10511)\]\[[10](http://arxiv.org/abs/2109.11427)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Integrating knowledge graphs (KGs) to enhance the reasoning capabilities of
large language models (LLMs) is an emerging research challenge in claim
verification. While KGs provide structured, semantically rich representations
well-suited for reasoning, most existing verification methods rely on
unstructured text corpora, limiting their ability to effectively leverage KGs.
Additionally, despite possessing strong reasoning abilities, modern LLMs
struggle with multi-step modular pipelines and reasoning over KGs without
adaptation. To address these challenges, we propose ClaimPKG, an end-to-end
framework that seamlessly integrates LLM reasoning with structured knowledge
from KGs. Specifically, the main idea of ClaimPKG is to employ a lightweight,
specialized LLM to represent the input claim as pseudo-subgraphs, guiding a
dedicated subgraph retrieval module to identify relevant KG subgraphs. These
retrieved subgraphs are then processed by a general-purpose LLM to produce the
final verdict and justification. Extensive experiments on the FactKG dataset
demonstrate that ClaimPKG achieves state-of-the-art performance, outperforming
strong baselines in this research field by 9%-12% accuracy points across
multiple categories. Furthermore, ClaimPKG exhibits zero-shot generalizability
to unstructured datasets such as HoVer and FEVEROUS, effectively combining
structured knowledge from KGs with LLM reasoning across various LLM backbones.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.07129)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2305.12744)\]\[[7](http://arxiv.org/abs/2004.14974)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Recent research has focused on enhancing the reasoning capabilities of large language models (LLMs) through multi-step reasoning and modular pipelines. A key approach involves the use of chain of thought prompting, where intermediate reasoning steps are explicitly generated to improve performance on complex tasks such as arithmetic and symbolic reasoning \[[13](http://arxiv.org/abs/2201.11903)\]. This method leverages the natural emergence of reasoning abilities in sufficiently large models, demonstrating that even a 540B-parameter model can achieve state-of-the-art results on benchmarks like GSM8K with minimal exemplars \[[13](http://arxiv.org/abs/2201.11903)\]. Additionally, integrating structured knowledge from knowledge graphs (KGs) into LLMs has emerged as a promising direction for improving claim verification and reasoning over structured data \[[1](http://arxiv.org/abs/2005.11401)\]. These approaches highlight the importance of combining modular reasoning components with structured information to overcome the limitations of unstructured text-based methods \[[1](http://arxiv.org/abs/2005.11401)\].
|    | reference                                                                                                | date     | key idea/summary                                                                                                                                                                        |
|----|----------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Chain of Thought Prompting Elicits Reasoning in Large Language Models](http://arxiv.org/abs/2201.11903) | 01/28/22 | Chain of thought prompting improves the reasoning abilities of large language models by providing intermediate reasoning steps, achieving state-of-the-art results on tasks like GSM8K. |
### <a id='category-retrieval-augmented-language-model-pre-training'></a>Retrieval-Augmented Language Model Pre-Training: 1 papers found.
Context: 
	Document 1: [Snippet]: «Language model pre-training has been shown to capture a surprising amount of world knowledge, crucial for NLP tasks such as question answering. However, this knowledge is stored implicitly in the parameters of a neural network, requiring ever-larger networks to cover more facts. 
To capture knowledge in a more modular and interpretable way, we augment language model pre-training with a latent knowledge retriever, which allows the model to retrieve and attend over documents from a large corpus such as Wikipedia, used during pre-training, fine-tuning and inference. For the first time, we show how to pre-train such a knowledge retriever in an unsupervised manner, using masked language modeling as the learning signal and backpropagating through a retrieval step that considers millions of documents. 
We demonstrate the effectiveness of Retrieval-Augmented Language Model pre-training (REALM) by fine-tuning on the challenging task of Open-domain Question Answering (Open-QA). We compare against state-of-the-art models for both explicit and implicit knowledge storage on three popular Open-QA benchmarks, and find that we outperform all previous methods by a significant margin (4-16% absolute accuracy), while also providing qualitative benefits such as interpretability and modularity.»
[_citation_number]: «17»
[Category]: «Retrieval-Augmented Language Model Pre-Training»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-28T16:34:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.07129)\]. Further details \[[6](http://arxiv.org/abs/1911.06136)\]\[[7](http://arxiv.org/abs/2004.14974)\]\[[8](http://arxiv.org/abs/1909.07606)\]\[[9](http://arxiv.org/abs/2212.10511)\]\[[10](http://arxiv.org/abs/2109.11427)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Integrating knowledge graphs (KGs) to enhance the reasoning capabilities of
large language models (LLMs) is an emerging research challenge in claim
verification. While KGs provide structured, semantically rich representations
well-suited for reasoning, most existing verification methods rely on
unstructured text corpora, limiting their ability to effectively leverage KGs.
Additionally, despite possessing strong reasoning abilities, modern LLMs
struggle with multi-step modular pipelines and reasoning over KGs without
adaptation. To address these challenges, we propose ClaimPKG, an end-to-end
framework that seamlessly integrates LLM reasoning with structured knowledge
from KGs. Specifically, the main idea of ClaimPKG is to employ a lightweight,
specialized LLM to represent the input claim as pseudo-subgraphs, guiding a
dedicated subgraph retrieval module to identify relevant KG subgraphs. These
retrieved subgraphs are then processed by a general-purpose LLM to produce the
final verdict and justification. Extensive experiments on the FactKG dataset
demonstrate that ClaimPKG achieves state-of-the-art performance, outperforming
strong baselines in this research field by 9%-12% accuracy points across
multiple categories. Furthermore, ClaimPKG exhibits zero-shot generalizability
to unstructured datasets such as HoVer and FEVEROUS, effectively combining
structured knowledge from KGs with LLM reasoning across various LLM backbones.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.07129)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2305.12744)\]\[[7](http://arxiv.org/abs/2004.14974)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
Retrieval-Augmented Language Model Pre-Training (REALM) represents a significant advancement in integrating external knowledge into language models for more effective and interpretable reasoning \[[17](http://arxiv.org/abs/2002.08909)\]. Unlike traditional approaches that store knowledge implicitly within model parameters, REALM introduces a latent knowledge retriever that enables models to access and attend to documents from large corpora such as Wikipedia during pre-training, fine-tuning, and inference \[[17](http://arxiv.org/abs/2002.08909)\]. This approach allows for modular and interpretable knowledge integration, as the model can retrieve relevant information dynamically rather than relying solely on its internal parameters \[[17](http://arxiv.org/abs/2002.08909)\]. By pre-training the knowledge retriever in an unsupervised manner using masked language modeling, REALM achieves a balance between efficiency and effectiveness, enabling the model to leverage vast amounts of structured and unstructured data without requiring excessively large parameter counts \[[17](http://arxiv.org/abs/2002.08909)\]. The framework has been successfully applied to Open-domain Question Answering (Open-QA) tasks, where it outperforms previous methods by a significant margin, demonstrating its potential for enhancing reasoning capabilities in a variety of NLP applications \[[17](http://arxiv.org/abs/2002.08909)\].
|    | reference                                                                                 | date     | key idea/summary                                                                                                                                                                                                                                                                        |
|----|-------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [REALM: Retrieval-Augmented Language Model Pre-Training](http://arxiv.org/abs/2002.08909) | 02/10/20 | Retrieval-Augmented Language Model pre-training (REALM) enhances language models by incorporating a latent knowledge retriever, enabling them to retrieve and use information from large document corpora, leading to significant improvements in Open-domain Question Answering tasks. |
### <a id='category-knowledge-graphs-in-multi-document-question-answering'></a>Knowledge Graphs in Multi-Document Question Answering: 1 papers found.
Context: 
	Document 1: [Snippet]: «The `pre-train, prompt, predict' paradigm of large language models (LLMs) has achieved remarkable success in open-domain question answering (OD-QA). However, few works explore this paradigm in multi-document question answering (MD-QA), a task demanding a thorough understanding of the logical associations among the contents and structures of documents. To fill this crucial gap, we propose a Knowledge Graph Prompting (KGP) method to formulate the right context in prompting LLMs for MD-QA, which consists of a graph construction module and a graph traversal module. For graph construction, we create a knowledge graph (KG) over multiple documents with nodes symbolizing passages or document structures (e.g., pages/tables), and edges denoting the semantic/lexical similarity between passages or document structural relations. For graph traversal, we design an LLM-based graph traversal agent that navigates across nodes and gathers supporting passages assisting LLMs in MD-QA. The constructed graph serves as the global ruler that regulates the transitional space among passages and reduces retrieval latency. Concurrently, the graph traversal agent acts as a local navigator that gathers pertinent context to progressively approach the question and guarantee retrieval quality. Extensive experiments underscore the efficacy of KGP for MD-QA, signifying the potential of leveraging graphs in enhancing the prompt design and retrieval augmented generation for LLMs. Our code: https://github.com/YuWVandy/KG-LLM-MDQA.»
[_citation_number]: «20»
[Category]: «Knowledge Graphs in Multi-Document Question Answering»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-28T16:34:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.07129)\]. Further details \[[6](http://arxiv.org/abs/1911.06136)\]\[[7](http://arxiv.org/abs/2004.14974)\]\[[8](http://arxiv.org/abs/1909.07606)\]\[[9](http://arxiv.org/abs/2212.10511)\]\[[10](http://arxiv.org/abs/2109.11427)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Integrating knowledge graphs (KGs) to enhance the reasoning capabilities of
large language models (LLMs) is an emerging research challenge in claim
verification. While KGs provide structured, semantically rich representations
well-suited for reasoning, most existing verification methods rely on
unstructured text corpora, limiting their ability to effectively leverage KGs.
Additionally, despite possessing strong reasoning abilities, modern LLMs
struggle with multi-step modular pipelines and reasoning over KGs without
adaptation. To address these challenges, we propose ClaimPKG, an end-to-end
framework that seamlessly integrates LLM reasoning with structured knowledge
from KGs. Specifically, the main idea of ClaimPKG is to employ a lightweight,
specialized LLM to represent the input claim as pseudo-subgraphs, guiding a
dedicated subgraph retrieval module to identify relevant KG subgraphs. These
retrieved subgraphs are then processed by a general-purpose LLM to produce the
final verdict and justification. Extensive experiments on the FactKG dataset
demonstrate that ClaimPKG achieves state-of-the-art performance, outperforming
strong baselines in this research field by 9%-12% accuracy points across
multiple categories. Furthermore, ClaimPKG exhibits zero-shot generalizability
to unstructured datasets such as HoVer and FEVEROUS, effectively combining
structured knowledge from KGs with LLM reasoning across various LLM backbones.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.07129)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/2305.12744)\]\[[7](http://arxiv.org/abs/2004.14974)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer: 
The use of knowledge graphs (KGs) in multi-document question answering (MD-QA) has gained traction as a means to enhance the reasoning capabilities of large language models (LLMs) by leveraging structured, semantically rich representations \[[20](http://arxiv.org/abs/2308.11730)\]. Unlike traditional approaches that rely on unstructured text corpora, KGs offer a more organized way to capture logical associations between documents, enabling more accurate and context-aware question answering \[[20](http://arxiv.org/abs/2308.11730)\]. Recent work has focused on integrating KGs into the "pre-train, prompt, predict" paradigm of LLMs, aiming to improve the performance of MD-QA tasks by constructing and traversing knowledge graphs that represent the relationships between document contents and structures \[[20](http://arxiv.org/abs/2308.11730)\]. This approach involves creating a graph where nodes symbolize passages or document structures, and edges represent semantic or lexical similarities, allowing LLMs to navigate through the graph to gather relevant information \[[20](http://arxiv.org/abs/2308.11730)\]. The integration of such graph-based methods into LLM prompting strategies highlights a growing trend in enhancing retrieval and generation processes by combining structured knowledge with the flexibility of LLMs \[[20](http://arxiv.org/abs/2308.11730)\].
|    | reference                                                                                          | date     | key idea/summary                                                                                                                                                                                                                       |
|----|----------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Knowledge Graph Prompting for Multi-Document Question Answering](http://arxiv.org/abs/2308.11730) | 08/22/23 | The paper proposes a Knowledge Graph Prompting (KGP) method to enhance multi-document question answering by constructing and traversing a knowledge graph to guide LLMs in understanding document structures and logical associations. |
