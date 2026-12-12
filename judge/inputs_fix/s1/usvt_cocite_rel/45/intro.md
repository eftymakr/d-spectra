## Related Works

Fine-grained emotion classification has emerged as a critical area within sentiment analysis, particularly in the context of user-generated content such as app reviews. While traditional approaches often focus on sentiment polarity (positive, negative, neutral) \[[11](http://arxiv.org/abs/2005.11882)\], recent work has emphasized the need for more nuanced emotion detection that captures the complexity of human emotional expression \[[13](http://arxiv.org/abs/2003.07723)\]. This is especially relevant in app reviews, where users express a wide range of emotions that go beyond simple sentiment categories \[[1](http://arxiv.org/abs/2005.00547)\].

Several datasets have been introduced to address the limitations of coarse-grained sentiment analysis. The GoEmotions dataset, for instance, includes 58k Reddit comments labeled for 27 emotion categories, demonstrating the potential of large-scale annotated data for fine-grained emotion detection \[[1](http://arxiv.org/abs/2005.00547)\]. Similarly, the SemEval-2018 Task 1: Affect in Tweets provides labeled data for emotion classification, intensity, and valence, supporting research in affective computing \[[14](https://www.semanticscholar.org/paper/66c8ab0b3b7698cf5333c3f7350a6eaa5302294b)\]. These datasets highlight the importance of diverse and representative data for training robust emotion classification models.

Annotation frameworks have also been developed to improve the quality and consistency of emotion labeling. The EmoBank corpus, for example, distinguishes between writer’s and reader’s perspectives in emotion annotation, offering insights into how different viewpoints affect annotation quality \[[8](http://arxiv.org/abs/2205.01996)\]. This aligns with findings that the writer’s perspective often yields superior annotation quality, although domain-specific variations exist \[[6](https://www.semanticscholar.org/paper/62024027ef084f94b7355e84a2562738f0b02542)\]. These studies underscore the challenges of achieving inter-annotator agreement and the need for well-defined annotation guidelines \[[6](https://www.semanticscholar.org/paper/62024027ef084f94b7355e84a2562738f0b02542)\].

Crowdsourcing has been explored as a method to generate large-scale emotion lexicons efficiently. The CROWDSOURCING A WORD–EMOTION ASSOCIATION LEXICON paper demonstrates how crowdsourcing can be used to create high-quality word-emotion associations, with strategies to mitigate annotation bias and improve reliability \[[3](http://arxiv.org/abs/1308.6297)\]. This approach has been particularly useful in overcoming the limitations of small, manually curated emotion lexicons \[[3](http://arxiv.org/abs/1308.6297)\].

Deep learning models have also been applied to emotion classification, with models like EmoNet achieving state-of-the-art results on 24 fine-grained emotion types \[[4](https://www.semanticscholar.org/paper/6a6f1b8ef3eefaf8027a76134859b44886a5f795)\]. These models leverage large annotated datasets to capture the nuances of emotional expression, although challenges remain in generalizing across domains and taxonomies \[[1](http://arxiv.org/abs/2005.00547)\]. Additionally, the use of emojis as a form of distant supervision has shown promise in improving model performance by providing diverse and noisy labels \[[10](http://arxiv.org/abs/1708.00524)\].

In summary, while significant progress has been made in fine-grained emotion classification, challenges remain in annotation consistency, domain adaptation, and model generalization. These challenges are particularly relevant in the context of app reviews, where the complexity of emotional expression requires both structured annotation frameworks and advanced machine learning techniques.

References:
1. GoEmotions: A Dataset of Fine-Grained Emotions [http://arxiv.org/abs/2005.00547]
2. Annotation, Modelling and Analysis of Fine-Grained Emotions on a Stance and Sentiment Detection Corpus [https://www.semanticscholar.org/paper/7d0531aaaa4dbf4033da964289843e7812262702]
3. CROWDSOURCING A WORD–EMOTION ASSOCIATION LEXICON [http://arxiv.org/abs/1308.6297]
4. EmoNet: Fine-Grained Emotion Detection with Gated Recurrent Neural Networks [https://www.semanticscholar.org/paper/6a6f1b8ef3eefaf8027a76134859b44886a5f795]
5. Emotions from Text: Machine Learning for Text-based Emotion Prediction [https://www.semanticscholar.org/paper/872352b0a53ab6cbb4420f81df64d215d86c7d9b]
6. Readers vs. Writers vs. Texts: Coping with Different Perspectives of Text Understanding in Emotion Annotation [https://www.semanticscholar.org/paper/62024027ef084f94b7355e84a2562738f0b02542]
7. Appraisal Theories for Emotion Classification in Text [http://arxiv.org/abs/2003.14155]
8. EmoBank: Studying the Impact of Annotation Perspective and Representation Format on Dimensional Emotion Analysis [http://arxiv.org/abs/2205.01996]
9. An Analysis of Annotated Corpora for Emotion Classification in Text [https://www.semanticscholar.org/paper/723f744455914bf1ead6ad267976a1500b7dee4a]
10. Using millions of emoji occurrences to learn any-domain representations for detecting sentiment, emotion and sarcasm [http://arxiv.org/abs/1708.00524]
11. Sentiment Analysis: Detecting Valence, Emotions, and Other Affectual States from Text [http://arxiv.org/abs/2005.11882]
12. How Do Users Like This Feature? A Fine Grained Sentiment Analysis of App Reviews [https://www.semanticscholar.org/paper/030ea3f854d688659500a949eac095cdba087682]
13. PO-EMO: Conceptualization, Annotation, and Modeling of Aesthetic Emotions in German and English Poetry [http://arxiv.org/abs/2003.07723]
14. SemEval-2018 Task 1: Affect in Tweets [https://www.semanticscholar.org/paper/66c8ab0b3b7698cf5333c3f7350a6eaa5302294b]
