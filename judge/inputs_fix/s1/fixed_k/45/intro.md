## Related Works

Fine-grained emotion classification in app reviews has received increasing attention in recent years due to its potential to uncover nuanced user sentiments and improve app development strategies. While sentiment polarity analysis (e.g., positive, negative, neutral) has been extensively studied \[[13](http://arxiv.org/abs/2006.09739)\], the task of identifying more detailed emotional states remains underexplored. This section reviews relevant works that have contributed to the understanding of emotion classification in text, particularly in the context of app reviews and user feedback.

Several studies have focused on the annotation of emotions in textual data, highlighting the challenges of subjective interpretation and the need for structured frameworks. For instance, GoEmotions is a large-scale dataset of 58,000 Reddit comments, annotated with 27 emotion categories, which has been used to evaluate and improve emotion classification models \[[2](http://arxiv.org/abs/2005.00547)\]. Similarly, the PO-EMO dataset explores aesthetic emotions in poetry, emphasizing the complexity of mixed and subtle emotional responses \[[5](http://arxiv.org/abs/2003.07723)\]. These datasets underscore the importance of fine-grained emotion labeling and the need for robust annotation guidelines.

In the context of app reviews, the emotional sentiment of users has been analyzed to gain insights into their satisfaction and behavior. A study by \[[3](http://arxiv.org/abs/1703.02256)\] analyzed over 7 million Apple AppStore reviews, demonstrating the potential of sentiment analysis to inform software engineering practices. Another work \[[15](http://arxiv.org/abs/1908.10816)\] explored the characteristics of app reviews and their human-written responses, identifying patterns that could aid in the development of automated responding systems. These studies highlight the growing interest in leveraging sentiment analysis for app development and user engagement.

The use of large language models (LLMs) for emotion annotation has also gained traction. A recent study \[[1](http://arxiv.org/abs/2412.07906)\] evaluated GPT-4’s performance on emotion annotation tasks, finding that it achieves high ratings in human evaluations, although differences between human and LLM annotations persist. This work suggests that LLMs can be integrated into emotion annotation pipelines to reduce manual effort and improve efficiency, while still preserving human input for quality control.

Furthermore, the application of encoder-only large language models for mobile app review feature extraction has shown promising results \[[9](http://arxiv.org/abs/2408.01063)\]. These models, when fine-tuned on annotated datasets, can improve the precision and recall of extracted features, enhancing the overall performance of sentiment and emotion analysis systems.

In summary, while sentiment polarity analysis has been widely studied, the field of fine-grained emotion classification in app reviews is still evolving. Existing works have laid the groundwork for structured annotation frameworks, large-scale datasets, and the integration of LLMs into emotion annotation pipelines. These contributions provide a foundation for further research into the complexities of emotional interpretation in user-generated content.

References:
1. \[[1](http://arxiv.org/abs/2412.07906)\] Rethinking Emotion Annotations in the Era of Large Language Models
2. \[[2](http://arxiv.org/abs/2005.00547)\] GoEmotions: A Dataset of Fine-Grained Emotions
3. \[[3](http://arxiv.org/abs/1703.02256)\] On the Emotion of Users in App Reviews
5. \[[5](http://arxiv.org/abs/2003.07723)\] PO-EMO: Conceptualization, Annotation, and Modeling of Aesthetic Emotions in German and English Poetry
9. \[[9](http://arxiv.org/abs/2408.01063)\] Leveraging encoder-only large language models for mobile app review feature extraction
