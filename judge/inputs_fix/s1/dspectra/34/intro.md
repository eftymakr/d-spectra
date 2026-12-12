## Related Works

Time series forecasting has been extensively studied, with recent advances focusing on improving accuracy, interpretability, and scalability. Traditional approaches, such as autoregressive models and Gaussian processes, have limitations in capturing complex temporal dependencies and handling large-scale datasets \[[15](https://www.semanticscholar.org/paper/1025b16f5fe8c0cc44d6775b6caf0bf7ceba3118)\]. More recently, deep learning models, particularly recurrent neural networks (RNNs) and transformers, have emerged as powerful tools for time series forecasting \[[17](https://www.semanticscholar.org/paper/0600a8982abb5ce087efd6ded007c19e4bfcad5d)\]. 

Transformers, in particular, have shown great potential in modeling long-range dependencies due to their self-attention mechanism. However, they face challenges in terms of computational efficiency and memory usage, especially for long time series \[[5](http://arxiv.org/abs/1907.00235)\]. To address these issues, several works have proposed modifications to the transformer architecture. For instance, PatchTST introduces a patching design that reduces the computational complexity of attention maps while retaining local semantic information \[[1](http://arxiv.org/abs/2211.14730)\]. Similarly, Autoformer employs an Auto-Correlation mechanism to improve efficiency and accuracy in long-term forecasting \[[4](http://arxiv.org/abs/2106.13008)\]. 

The issue of non-stationarity in time series has also been a focus of recent research. Non-stationary Transformers address this by introducing a framework that balances series predictability with model capability, reducing mean squared error by up to 49.43% compared to state-of-the-art models \[[6](http://arxiv.org/abs/2205.14415)\]. Additionally, the use of self-supervised learning has gained traction, with models like PatchTST demonstrating superior performance when pre-trained on large datasets \[[1](http://arxiv.org/abs/2211.14730)\]. 

In the context of financial time series forecasting, recent studies have explored the integration of large language models (LLMs) to enhance reasoning and interpretability. For example, a study on NASDAQ-100 stocks demonstrated that LLMs can effectively reason over textual news and price data, providing explainable forecasts \[[11](http://arxiv.org/abs/2306.11025)\]. This aligns with the goal of the proposed RTS-PnO framework, which aims to improve both forecasting accuracy and allocation decisions in financial applications.

The challenge of multi-horizon forecasting has also been addressed through various architectures. Temporal Fusion Transformers (TFT) combine recurrent and self-attention layers to model both short- and long-term dependencies, while also providing interpretable insights into temporal dynamics \[[3](http://arxiv.org/abs/1912.09363)\]. Similarly, the LSTNet framework leverages convolutional and recurrent networks to capture both local and global patterns in time series data \[[9](http://arxiv.org/abs/1703.07015)\]. 

In addition to model architecture, the issue of uncertainty quantification has been a key focus. The Deep Factors approach combines deep neural networks with classical models to handle uncertainty, offering a hybrid framework that balances data efficiency and accuracy \[[20](http://arxiv.org/abs/1905.12417)\]. This is particularly relevant for the RTS-PnO framework, which incorporates adaptive forecasting uncertainty calibration.

Overall, the recent advancements in time series forecasting highlight the importance of addressing both model efficiency and interpretability, especially in complex and dynamic domains such as finance. The proposed RTS-PnO framework builds upon these advances by introducing a risk-aware approach that aligns forecasting with allocation decisions.

References  
\[[1](http://arxiv.org/abs/2211.14730)\] A Time Series is Worth 64 Words: Long-term Forecasting with Transformers  
\[[2](http://arxiv.org/abs/1809.04206)\] Deep Factors for Forecasting  
\[[3](http://arxiv.org/abs/1912.09363)\] Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting  
\[[4](http://arxiv.org/abs/2106.13008)\] Autoformer: Decomposition Transformers with Auto-Correlation for Long-Term Series Forecasting  
\[[5](http://arxiv.org/abs/1907.00235)\] Enhancing the Locality and Breaking the Memory Bottleneck of Transformer on Time Series Forecasting  
\[[6](http://arxiv.org/abs/2205.14415)\] Non-stationary Transformers: Exploring the Stationarity in Time Series Forecasting  
\[[9](http://arxiv.org/abs/1703.07015)\] Modeling Long- and Short-Term Temporal Patterns with Deep Neural Networks  
\[[11](http://arxiv.org/abs/2306.11025)\] Temporal Data Meets LLM - Explainable Financial Time Series Forecasting
