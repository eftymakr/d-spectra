## Related Works

Personalized outfit generation has been a focal point in recent research, driven by the need to provide users with fashion recommendations that are both compatible and tailored to their preferences. Early works focused on outfit compatibility and item similarity, often using rule-based systems or simple machine learning models \[[3](http://arxiv.org/abs/1803.09196)\]. However, these approaches lacked the ability to capture complex stylistic relationships and user-specific preferences. 

The introduction of deep learning models has significantly advanced the field. For instance, \[[3](http://arxiv.org/abs/1803.09196)\] proposed a method to learn item compatibility by considering the types of items and their stylistic relationships, achieving improvements over state-of-the-art methods. Similarly, \[[10](http://arxiv.org/abs/1902.08009)\] introduced a graph-based approach to model outfit compatibility, representing outfits as subgraphs and using node-wise graph neural networks to better capture interactions between items. This work demonstrated superior performance in compatibility prediction and fill-in-the-blank tasks.

Recent studies have also explored the use of neural networks for outfit generation and recommendation. \[[19](http://arxiv.org/abs/2204.04812)\] introduced OutfitTransformer, which uses self-attention mechanisms to learn effective outfit-level representations, enabling compatibility prediction and complementary item retrieval. This model was trained using a set-wise outfit ranking loss, which improved retrieval performance. Additionally, \[[1](http://arxiv.org/abs/1905.01866)\] proposed a Personalized Outfit Generation (POG) model that connects user preferences with a Transformer architecture, achieving strong results in both compatibility and personalization metrics. The POG model was deployed on a large-scale platform, demonstrating its industrial applicability.

Another key area of research is the use of reinforcement learning for outfit generation. \[[21](http://arxiv.org/abs/1906.07273)\] introduced a method that generates outfits matching a user-specified theme, using text and image embeddings to measure item-query coherence. A discriminator was used to compute compatibility between fashion items, leading to a compatibility prediction method that meets or exceeds the state of the art. This approach combines item-item compatibility and item-query coherence to construct outfits that are both thematically relevant and compatible.

The importance of user preferences and feedback has also been emphasized in recent works. \[[16](http://arxiv.org/abs/2203.02155)\] showed that fine-tuning language models with human feedback can significantly improve their alignment with user intent, leading to more truthful and helpful outputs. This principle has been applied to fashion recommendation systems, where user feedback is used to refine models and improve personalization. \[[20](https://www.semanticscholar.org/paper/396b400370ec78275b239ded03c1eba9d073f5eb)\] introduced a framework for personalized capsule wardrobe creation that integrates both garment modeling and user modeling, considering user preferences, body shapes, and consumption habits.

In addition, \[[12](http://arxiv.org/abs/1509.07473)\] proposed a framework to learn visual compatibility across categories, using co-occurrence data from user behavior to train a Siamese CNN. This approach enabled the generation of compatible outfits with items from different categories. \[[18](http://arxiv.org/abs/1708.04014)\] introduced Style2Vec, a vector representation model for fashion items based on distributional semantics, which outperformed other baselines in style classification tasks.

Finally, \[[22](http://arxiv.org/abs/1912.08967)\] proposed a framework for complementary item retrieval that uses a category-based subspace attention network and an outfit ranking loss to better model item relationships within an outfit. This approach outperformed state-of-the-art methods in both compatibility prediction and complementary item retrieval.

1. \[[3](http://arxiv.org/abs/1803.09196)\]  
2. \[[10](http://arxiv.org/abs/1902.08009)\]  
3. \[[19](http://arxiv.org/abs/2204.04812)\]  
4. \[[1](http://arxiv.org/abs/1905.01866)\]  
5. \[[21](http://arxiv.org/abs/1906.07273)\]  
6. \[[16](http://arxiv.org/abs/2203.02155)\]  
7. \[[20](https://www.semanticscholar.org/paper/396b400370ec78275b239ded03c1eba9d073f5eb)\]  
8. \[[12](http://arxiv.org/abs/1509.07473)\]  
9. \[[18](http://arxiv.org/abs/1708.04014)\]  
10. \[[22](http://arxiv.org/abs/1912.08967)\]
