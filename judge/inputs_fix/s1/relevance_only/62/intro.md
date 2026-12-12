## Related Works

Generative retrieval has emerged as a promising alternative to traditional retrieval methods, which rely on static index structures and separate encoding and decoding stages \[[10](https://www.semanticscholar.org/paper/5beaeee1e27007bd12967480bb9c379cebd15e6e)\]. Instead, generative retrieval integrates the entire retrieval process into a single, differentiable model, enabling the direct generation of document identifiers (docids) from queries \[[10](https://www.semanticscholar.org/paper/5beaeee1e27007bd12967480bb9c379cebd15e6e)\]. This paradigm has attracted significant attention due to its potential for improved efficiency and seamless integration with large language models (LLMs) \[[10](https://www.semanticscholar.org/paper/5beaeee1e27007bd12967480bb9c379cebd15e6e)\]. However, the generalization capabilities of generative retrieval on out-of-distribution corpora remain a critical challenge \[[10](https://www.semanticscholar.org/paper/5beaeee1e27007bd12967480bb9c379cebd15e6e)\].

Several studies have explored the limitations of generative retrieval, particularly in terms of constrained decoding and beam search strategies. For instance, \[[1](http://arxiv.org/abs/2305.11841)\] highlights that existing generative retrieval techniques have primarily been evaluated on small-scale corpora, typically up to 100k documents, and that scaling to larger datasets remains a significant challenge. This underscores the need for more robust methods that can generalize effectively across diverse and large-scale document collections.

In the context of book search, \[[2](http://arxiv.org/abs/2501.11034)\] introduces the Generative Retrieval for Book Search (GBS) framework, which addresses the unique challenges of handling complex, multi-faceted book information. GBS incorporates data augmentation and outline-oriented book encoding to improve the model's ability to retain hierarchical information and generate accurate docids. This work demonstrates the potential of generative retrieval in specialized domains where document structure plays a crucial role.

The issue of multi-graded relevance has also been addressed in generative retrieval. \[[3](http://arxiv.org/abs/2409.18409)\] proposes the GR$^2$ framework, which extends generative retrieval to accommodate multiple relevance levels by incorporating multi-graded constrained contrastive training. This approach ensures that the generated docids are both relevant and distinct, improving the model's ability to handle nuanced relevance judgments.

In addition to relevance, the interpretability and accuracy of retrieved results have been a focus of recent research. \[[4](http://arxiv.org/abs/2412.11919)\] introduces RetroLLM, a unified framework that integrates retrieval and generation, enabling LLMs to generate fine-grained evidence directly from the corpus. RetroLLM mitigates hallucinations by incorporating hierarchical FM-Index constraints and forward-looking constrained decoding strategies, enhancing the reliability of generated results.

The challenge of ranking retrieved documents has also been addressed. \[[5](http://arxiv.org/abs/2407.19829)\] proposes a learning-to-rank framework for generative retrieval (LTRGR), which optimizes the autoregressive model toward the final passage ranking target through a rank loss. This approach bridges the gap between the learning objective of autoregressive models and the desired passage ranking target, leading to improved performance on public benchmarks.

Finally, \[[6](http://arxiv.org/abs/2306.15222)\] explores the practicality of generative retrieval on dynamic corpora, demonstrating that generative retrieval models can be trained to perform effectively on large-scale standard retrieval benchmarks. This work highlights the adaptability and efficiency of generative retrieval in real-world scenarios where document collections are constantly updated.

---

1. \[[1](http://arxiv.org/abs/2305.11841)\] How Does Generative Retrieval Scale to Millions of Passages?  
2. \[[2](http://arxiv.org/abs/2501.11034)\] Generative Retrieval for Book Search  
3. \[[3](http://arxiv.org/abs/2409.18409)\] Generative Retrieval Meets Multi-Graded Relevance  
4. \[[4](http://arxiv.org/abs/2412.11919)\] RetroLLM: Empowering Large Language Models to Retrieve Fine-grained Evidence within Generation  
5. \[[5](http://arxiv.org/abs/2407.19829)\] Generative Retrieval with Preference Optimization for E-commerce Search  
6. \[[6](http://arxiv.org/abs/2306.15222)\] Learning to Rank in Generative Retrieval  
7. \[[7](http://arxiv.org/abs/2204.10628)\] Autoregressive Search Engines: Generating Substrings as Document Identifiers  
8. \[[8](http://arxiv.org/abs/2502.19732)\] Speculative Decoding and Beyond: An In-Depth Survey of Techniques  
9. \[[9](http://arxiv.org/abs/2408.02152)\] Generative Retrieval with Few-shot Indexing  
10. \[[10](https://www.semanticscholar.org/paper/5beaeee1e27007bd12967480bb9c379cebd15e6e)\] Recent Advances in Generative Information Retrieval
