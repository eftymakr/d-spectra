## Related Works

Recent advances in deep learning have enabled significant progress in understanding DNA sequences and their functional implications. Early approaches to DNA pre-training primarily relied on unsupervised paradigms, such as autoencoders or self-supervised learning, to learn representations from raw DNA sequences \[[10]()\]. However, these methods often fail to capture the complex regulatory signals that govern gene expression and chromatin states, which are influenced by genomic profiles like chromatin accessibility and histone modifications \[[10]()\]. As a result, pure sequence-based pre-training has been shown to yield suboptimal results \[[10]()\].

To address this limitation, researchers have explored supervised pre-training strategies that incorporate genomic profiles as additional signals during training. For instance, supervised sequence-to-activity models have been developed to predict genome-wide chromatin states or gene expression levels directly from DNA sequences \[[1](http://arxiv.org/abs/2411.11158)\]. These models leverage labeled data to improve the accuracy of variant effect predictions, particularly for non-coding variants that are prevalent in genome-wide association studies \[[1](http://arxiv.org/abs/2411.11158)\]. Similarly, the Nucleotide Transformer \[[10]()\] and DNABERT \[[11]()\] have been introduced as foundation models that incorporate bidirectional transformers to better capture the contextual relationships within DNA sequences. These models have demonstrated improved performance in predicting regulatory elements and functional variants.

The use of mixture-of-experts (MoE) architectures has also gained traction in genomics. The Switch Transformer \[[5](http://arxiv.org/abs/2101.03961)\] and HyenaDNA \[[3](http://arxiv.org/abs/2306.15794)\] have demonstrated that MoE can effectively scale to large models while maintaining computational efficiency. HyenaDNA, in particular, leverages long-range modeling capabilities to achieve single-nucleotide resolution, which is crucial for identifying subtle genetic variations that impact protein function \[[3](http://arxiv.org/abs/2306.15794)\]. Additionally, the Adaptive Mixtures of Local Experts \[[13]()\] have been proposed to improve the adaptability of models across different genomic contexts, further enhancing the generalization of DNA representation learning.

In parallel, several studies have focused on the application of deep learning models for predicting the effects of non-coding variants. These include supervised models that integrate long-range interactions to improve gene expression prediction \[[9]()\], as well as models that use convolutional neural networks to predict regulatory activity across chromosomes \[[7]()\]. These approaches highlight the importance of incorporating both sequence and genomic profile information to achieve more accurate variant effect predictions \[[1](http://arxiv.org/abs/2411.11158)\]\[[7]()\]\[[9]()\].

Overall, the field has seen a shift from purely sequence-based pre-training to more comprehensive models that integrate genomic profiles and leverage advanced architectures like MoE to improve performance. These developments have laid the groundwork for the proposed SPACE model, which builds upon these insights to achieve state-of-the-art results in genomic profile prediction.

References:
1. \[[1](http://arxiv.org/abs/2411.11158)\] Leveraging genomic deep learning models for non-coding variant effect prediction
2. \[[2](http://arxiv.org/abs/1810.04805)\] BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding
3. \[[3](http://arxiv.org/abs/2306.15794)\] HyenaDNA: Long-Range Genomic Sequence Modeling at Single Nucleotide Resolution
4. \[[4](http://arxiv.org/abs/1701.06538)\] Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer
5. \[[5](http://arxiv.org/abs/2101.03961)\] Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity
6. \[[6]()\] Predicting effects of noncoding variants with deep learning--based sequence model
7. \[[7]()\] Sequential regulatory activity prediction across chromosomes with convolutional neural networks
8. \[[8]()\] Deep learning sequence-based ab initio prediction of variant effects on expression and disease risk
9. \[[9]()\] Effective gene expression prediction from sequence by integrating long-range interactions
10. \[[10]()\] Nucleotide Transformer: building and evaluating robust foundation models for human genomics
11. \[[11]()\] DNABERT: pre-trained Bidirectional Encoder Representations from Transformers model for DNA-language in genome
12. \[[12]()\] DNABERT-2: Efficient Foundation Model and Benchmark For Multi-Species Genomes
13. \[[13]()\] Adaptive Mixtures of Local Experts
