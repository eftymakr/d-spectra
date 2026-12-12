## Related Works

Personalized outfit generation has been a focal point in recent research, with a growing emphasis on generating compatible and personalized fashion items. Early approaches primarily focused on outfit compatibility, often using rule-based systems or simple similarity metrics \[[1](http://arxiv.org/abs/1807.03133)\]. However, these methods lacked the flexibility and adaptability required to capture the nuanced preferences of individual users. More recent works have leveraged deep learning to model the complex relationships between fashion items and user preferences \[[2](http://arxiv.org/abs/1608.03016)\].

Several studies have explored the use of neural networks for outfit generation and compatibility prediction. For instance, \[[3](http://arxiv.org/abs/1905.01866)\] introduced a bidirectional LSTM model to learn compatibility relationships between fashion items by treating an outfit as a sequence. This approach enabled the model to predict the next item in a sequence, thereby improving compatibility. Similarly, \[[4](http://arxiv.org/abs/1803.09196)\] proposed a Siamese network-based approach to learn compatibility metrics by comparing pairs of items, which was later extended to handle cross-category compatibility \[[5](http://arxiv.org/abs/1711.02231)\].

The importance of user preferences in outfit generation has also been emphasized. \[[6](http://arxiv.org/abs/1712.02662)\] introduced a system that scores fashion outfit candidates based on appearance and metadata, leveraging popularity on fashion websites to supervise the scoring component. This work laid the foundation for more sophisticated personalization techniques. \[[7](http://arxiv.org/abs/1707.05691)\] further advanced this idea by proposing a Personalized Outfit Generation (POG) model that connects user preferences with a Transformer architecture, achieving significant improvements in both compatibility and personalization metrics.

Another key contribution is the development of models that can generate new fashion items based on user preferences. \[[8](http://arxiv.org/abs/1805.00313)\] introduced an Attribute-GAN model that generates clothing-match pairs by incorporating semantic attributes, while \[[9](http://arxiv.org/abs/1509.07473)\] proposed a framework that uses a pyramid style extractor to generate realistic outfit images. These models demonstrated the potential of generative adversarial networks (GANs) in creating new fashion items that align with user preferences.

The challenge of generating outfits from incomplete information has also been addressed. \[[10](https://www.semanticscholar.org/paper/b5f488dd55024f0db2cabb73b055002b5d995be9)\] proposed a model that fills in missing items in an outfit by learning compatibility relationships from a large-scale dataset. This work was later extended to include both visual and textual modalities \[[11](http://arxiv.org/abs/1506.04757)\]. Additionally, \[[12](http://arxiv.org/abs/1904.00741)\] introduced a multilayer neural network that learns embeddings of items in a latent style space, enabling the generation of compatible outfits.

Recent advancements have also focused on the integration of user feedback and multi-expert evaluations to improve the personalization of outfit generation. \[[13](https://www.semanticscholar.org/paper/762ec45448e915142f355848265d10dd55ab470f)\] introduced a framework that uses a two-level attention mechanism to capture user preferences, while \[[14](http://arxiv.org/abs/1708.04014)\] proposed a system that generates new items based on user queries and style preferences. These models have shown promising results in aligning generated outfits with user preferences.

In summary, the field of personalized outfit generation has seen significant advancements, with a growing emphasis on deep learning models that can capture both compatibility and personalization. While existing methods have made strides in these areas, the proposed framework, FashionDPO, aims to further enhance personalization by leveraging direct preference optimization and multi-expert feedback \[[15](http://arxiv.org/abs/1707.03376)\].

References:

1. \[[3](http://arxiv.org/abs/1905.01866)\]  
2. \[[4](http://arxiv.org/abs/1803.09196)\]  
3. \[[5](http://arxiv.org/abs/1711.02231)\]  
4. \[[6](http://arxiv.org/abs/1712.02662)\]  
5. \[[7](http://arxiv.org/abs/1707.05691)\]  
6. \[[8](http://arxiv.org/abs/1805.00313)\]  
7. \[[9](http://arxiv.org/abs/1509.07473)\]  
8. \[[10](https://www.semanticscholar.org/paper/b5f488dd55024f0db2cabb73b055002b5d995be9)\]  
9. \[[11](http://arxiv.org/abs/1506.04757)\]  
10. \[[12](http://arxiv.org/abs/1904.00741)\]  
11. \[[13](https://www.semanticscholar.org/paper/762ec45448e915142f355848265d10dd55ab470f)\]  
12. \[[14](http://arxiv.org/abs/1708.04014)\]  
13. \[[15](http://arxiv.org/abs/1707.03376)\]
