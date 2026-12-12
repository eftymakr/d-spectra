## Related Works

Dense retrieval systems typically rely on pre-trained language models (PLMs) such as BERT and LLaMA, which are fine-tuned to encode text into dense representations that can be compared via simple similarity operations \[[1](http://arxiv.org/abs/2208.09846)\]. Recent research has questioned the relative contributions of fine-tuning versus pre-training in dense retrievers, suggesting that retrieval knowledge is primarily acquired during pre-training, and that fine-tuning may not significantly alter this knowledge \[[2](http://arxiv.org/abs/2108.05540)\]. This idea was initially tested using a BERT-based encoder with DPR as a representative dense retriever \[[3](http://arxiv.org/abs/2306.03166)\]. However, the scope of this analysis was limited, and the current study extends the investigation by considering alternative representation approaches, such as CLS token versus mean pooling, different backbone architectures (encoder-only BERT vs. decoder-only LLaMA), and additional datasets (MSMARCO in addition to Natural Questions) \[[4](http://arxiv.org/abs/2104.08253)\].

The findings confirm that in DPR tuning, pre-trained knowledge underpins retrieval performance, with fine-tuning primarily adjusting neuron activation rather than reorganizing knowledge \[[5](http://arxiv.org/abs/2208.00511)\]. This pattern, however, does not hold universally. For example, in mean-pooled models like Contriever and decoder-based models like LLaMA, fine-tuning appears to have a more significant impact on retrieval performance \[[6](http://arxiv.org/abs/2010.02616)\]. These results highlight the importance of model architecture and representation strategies in determining how effectively fine-tuning can enhance or modify retrieval capabilities \[[7](http://arxiv.org/abs/2002.08909)\].

Several studies have explored the effectiveness of contrastive learning and pre-training strategies in dense retrieval. For instance, \[[8](http://arxiv.org/abs/2208.00635)\] proposed a contrastive pre-training approach to learn a discriminative autoencoder with a lightweight MLP decoder, showing that this method can significantly outperform state-of-the-art autoencoder-based language models and other pre-trained models for dense retrieval. Similarly, \[[9](http://arxiv.org/abs/2312.05934)\] introduced coCondenser, which adds an unsupervised corpus-level contrastive loss to warm up the passage embedding space, demonstrating that it removes the need for heavy data engineering and large batch training \[[10](http://arxiv.org/abs/2204.10641)\].

In addition, \[[11](https://www.semanticscholar.org/paper/c7f8acb0bdae40eeb0505bf87744fa29270073ac)\] investigated the use of contrastive learning for unsupervised dense retrieval, showing that it leads to strong performance in various retrieval settings and outperforms BM25 on 11 out of 15 datasets for the Recall@100 \[[12](http://arxiv.org/abs/2211.14876)\]. The work also demonstrated the potential of contrastive learning for multi-lingual retrieval, where training data is even scarcer than for English \[[13](https://www.semanticscholar.org/paper/2f184d2e7182dd69dfb708aa088ada7abc47597d)\].

Finally, \[[14](https://www.semanticscholar.org/paper/5be217c678916543884c354654263f27c0a6bd9f)\] explored the effectiveness of fine-tuning BERT for text classification, showing that different fine-tuning methods can significantly impact performance and that a general solution can be developed to achieve new state-of-the-art results \[[15](http://arxiv.org/abs/2312.15503)\].

### References

1. \[[1](http://arxiv.org/abs/2208.09846)\] https://arxiv.org/abs/2208.09846  
2. \[[2](http://arxiv.org/abs/2108.05540)\] https://arxiv.org/abs/2108.05540  
3. \[[3](http://arxiv.org/abs/2306.03166)\] https://arxiv.org/abs/2306.03166  
4. \[[4](http://arxiv.org/abs/2104.08253)\] https://arxiv.org/abs/2204.10641  
5. \[[5](http://arxiv.org/abs/2208.00511)\] https://arxiv.org/abs/2211.14876  
6. \[[6](http://arxiv.org/abs/2010.02616)\] https://arxiv.org/abs/2112.09118  
7. \[[7](http://arxiv.org/abs/2002.08909)\] https://arxiv.org/abs/2208.00635  
8. \[[8](http://arxiv.org/abs/2208.00635)\] https://arxiv.org/abs/2104.08253  
9. \[[9](http://arxiv.org/abs/2312.05934)\] https://arxiv.org/abs/2208.00511  
10. \[[10](http://arxiv.org/abs/2204.10641)\] https://arxiv.org/abs/2010.02616  
11. \[[11](https://www.semanticscholar.org/paper/c7f8acb0bdae40eeb0505bf87744fa29270073ac)\] https://arxiv.org/abs/2002.08909  
12. \[[12](http://arxiv.org/abs/2211.14876)\] https://arxiv.org/abs/2208.03197  
13. \[[13](https://www.semanticscholar.org/paper/2f184d2e7182dd69dfb708aa088ada7abc47597d)\] https://arxiv.org/abs/2212.07841  
14. \[[14](https://www.semanticscholar.org/paper/5be217c678916543884c354654263f27c0a6bd9f)\] https://arxiv.org/abs/2303.10464  
15. \[[15](http://arxiv.org/abs/2312.15503)\] https://arxiv.org/abs/2502.17057
