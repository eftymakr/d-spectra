## Related Works

Fine-grained emotion classification has emerged as a critical area within sentiment analysis, particularly in the context of user-generated content such as app reviews. While traditional sentiment analysis often focuses on polarity (positive, negative, neutral) \[[17](https://www.semanticscholar.org/paper/12d0353ce8b41b7e5409e5a4a611110aee33c7bc)\], recent work has emphasized the need for more nuanced emotion detection that captures the complexity of human emotional expression \[[13](https://www.semanticscholar.org/paper/6a6f1b8ef3eefaf8027a76134859b44886a5f795)\]. This is especially relevant in app reviews, where users often express a wide range of emotions that go beyond simple sentiment labels \[[15](https://www.semanticscholar.org/paper/030ea3f854d688659500a949eac095cdba087682)\]. 

Several studies have explored the creation of large-scale emotion datasets to facilitate research in this area. The GoEmotions dataset, for instance, includes 58,000 manually annotated Reddit comments, labeled for 27 emotion categories or neutral \[[1](http://arxiv.org/abs/2005.00547)\]. This dataset has been used to evaluate the performance of BERT-based models, achieving an average F1-score of 0.46 \[[1](http://arxiv.org/abs/2005.00547)\]. Similarly, the CROWDSOURCING A WORD–EMOTION ASSOCIATION LEXICON paper describes the use of crowdsourcing to generate a large, high-quality word-emotion lexicon, demonstrating that this approach can yield reliable results \[[4](http://arxiv.org/abs/1308.6297)\]. 

In the context of app reviews, the On the Emotion of Users in App Reviews paper analyzed over seven million reviews from the Apple AppStore, highlighting the importance of emotional sentiment in understanding user experiences \[[2](http://arxiv.org/abs/1703.02256)\]. The paper also discusses the challenges of using sentiment analysis for software engineering applications, emphasizing the need for more sophisticated models \[[2](http://arxiv.org/abs/1703.02256)\]. 

The development of structured annotation frameworks has also been a focus of recent research. The Annotation, Modelling and Analysis of Fine-Grained Emotions on a Stance and Sentiment Detection Corpus paper extends the SemEval 2016 dataset with emotion annotations, analyzing annotation reliability and exploring the relationship between emotion and other annotation layers such as stance and sentiment \[[5](https://www.semanticscholar.org/paper/7d0531aaaa4dbf4033da964289843e7812262702)\]. This work contributes to the growing body of research on fine-grained emotion detection in social media \[[5](https://www.semanticscholar.org/paper/7d0531aaaa4dbf4033da964289843e7812262702)\]. 

The use of large language models (LLMs) for emotion classification has also been explored. The Sentiment Analysis in the Era of Large Language Models: A Reality Check paper evaluates the performance of LLMs on various sentiment analysis tasks, showing that while they perform well on simpler tasks, they lag behind in more complex ones \[[12](http://arxiv.org/abs/2305.15005)\]. This aligns with findings from the EmoNet paper, which developed a large dataset for fine-grained emotion detection and achieved state-of-the-art results using gated recurrent neural networks \[[13](https://www.semanticscholar.org/paper/6a6f1b8ef3eefaf8027a76134859b44886a5f795)\]. 

In addition, the work by \[[16](https://www.semanticscholar.org/paper/62024027ef084f94b7355e84a2562738f0b02542)\] examines how different perspectives—such as the writer’s, reader’s, or text’s point of view—can affect the quality of emotion annotations. The study found that the writer’s perspective generally yields better annotation quality, though this may vary depending on the domain \[[16](https://www.semanticscholar.org/paper/62024027ef084f94b7355e84a2562738f0b02542)\]. 

These studies collectively highlight the challenges and opportunities in fine-grained emotion classification, particularly in the context of app reviews. They underscore the need for structured annotation frameworks, high-quality datasets, and advanced models capable of capturing the complexity of human emotions \[[1](http://arxiv.org/abs/2005.00547)\]\[[2](http://arxiv.org/abs/1703.02256)\]\[[4](http://arxiv.org/abs/1308.6297)\]\[[5](https://www.semanticscholar.org/paper/7d0531aaaa4dbf4033da964289843e7812262702)\]\[[12](http://arxiv.org/abs/2305.15005)\]\[[13](https://www.semanticscholar.org/paper/6a6f1b8ef3eefaf8027a76134859b44886a5f795)\]\[[16](https://www.semanticscholar.org/paper/62024027ef084f94b7355e84a2562738f0b02542)\].

### References

1. GoEmotions: A Dataset of Fine-Grained Emotions [http://arxiv.org/abs/2005.00547]  
2. On the Emotion of Users in App Reviews [http://arxiv.org/abs/1703.02256]  
3. Sentiment Analysis and Opinion Mining [https://www.semanticscholar.org/paper/33c95f4d13958e65e676a9cd64bd4d8df0fdb44d]  
4. CROWDSOURCING A WORD–EMOTION ASSOCIATION LEXICON [http://arxiv.org/abs/1308.6297]  
5. Annotation, Modelling and Analysis of Fine-Grained Emotions on a Stance and Sentiment Detection Corpus [https://www.semanticscholar.org/paper/7d0531aaaa4dbf4033da964289843e7812262702]  
6. Capturing Reliable Fine-Grained Sentiment Associations by Crowdsourcing and Best–Worst Scaling [http://arxiv.org/abs/1712.01741]  
7. Sentiment Analysis: Detecting Valence, Emotions, and Other Affectual States from Text [http://arxiv.org/abs/2005.11882]  
8. PO-EMO: Conceptualization, Annotation, and Modeling of Aesthetic Emotions in German and English Poetry [http://arxiv.org/abs/2003.07723]  
9. Dimensional Modeling of Emotions in Text with Appraisal Theories: Corpus Creation, Annotation Reliability, and Prediction [http://arxiv.org/abs/2206.05238]  
10. Appraisal Theories for Emotion Classification in Text [http://arxiv.org/abs/2003.14155]  
11. SENTIWORDNET: A Publicly Available Lexical Resource for Opinion Mining [https://www.semanticscholar.org/paper/96761dc3d8adaeff44eb9c07501eb3109802ee4b]  
12. Sentiment Analysis in the Era of Large Language Models: A Reality Check [http://arxiv.org/abs/2305.15005]  
13. EmoNet: Fine-Grained Emotion Detection with Gated Recurrent Neural Networks [https://www.semanticscholar.org/paper/6a6f1b8ef3eefaf8027a76134859b44886a5f795]  
14. Explanation Needs in App Reviews: Taxonomy and Automated Detection [http://arxiv.org/abs/2307.04367]  
15. How Do Users Like This Feature? A Fine Grained Sentiment Analysis of App Reviews [https://www.semanticscholar.org/paper/030ea3f854d688659500a949eac095cdba087682]  
16. Readers vs. Writers vs. Texts: Coping with Different Perspectives of Text Understanding in Emotion Annotation [https://www.semanticscholar.org/paper/62024027ef084f94b7355e84a2562738f0b02542]  
17. Thumbs up? Sentiment Classification using Machine Learning Techniques [https://www.semanticscholar.org/paper/12d0353ce8b41b7e5409e5a4a611110aee33c7bc]
