## Related Works

Time series forecasting has been a cornerstone in financial applications, with recent advancements focusing on improving accuracy and robustness in the presence of uncertainty. Traditional approaches such as prediction-only or predict-then-optimize (PnO) methods suffer from goal mismatch, where the forecasting and optimization objectives are not aligned \[[1](http://arxiv.org/abs/2211.14730)\]. This issue is further exacerbated by the introduction of state-of-the-art forecasting models, which can introduce additional uncertainty due to their inherent complexity \[[2](http://arxiv.org/abs/1912.09363)\]. To address these challenges, several works have explored hybrid or end-to-end frameworks that integrate forecasting and decision-making processes.

The predict-then-optimize paradigm has been widely studied, with models like DeepAR \[[8](http://arxiv.org/abs/1704.04110)\] demonstrating significant improvements in probabilistic forecasting by leveraging autoregressive recurrent networks. However, these models often assume a fixed structure and may not adapt well to varying forecasting horizons or uncertainty levels \[[9](http://arxiv.org/abs/2310.01728)\]. Similarly, the Temporal Fusion Transformer (TFT) \[[2](http://arxiv.org/abs/1912.09363)\] introduces an interpretable architecture for multi-horizon forecasting, combining recurrent and attention-based layers to capture both local and long-term dependencies. While TFT provides insights into temporal dynamics, it still relies on a fixed model structure and does not explicitly address the alignment between forecasting and optimization objectives.

Recent work has focused on developing models that are more flexible and robust to uncertainty. The PatchTST \[[1](http://arxiv.org/abs/2211.14730)\] framework introduces a segmentation-based approach to time series forecasting, where subseries-level patches are used as input tokens to Transformers. This design reduces computational complexity while retaining local semantic information. Similarly, the Non-stationary Transformers \[[3](http://arxiv.org/abs/2205.14415)\] framework addresses the challenge of modeling non-stationary data by incorporating series stationarization and de-stationary attention mechanisms. These approaches aim to improve the robustness of forecasting models in real-world scenarios where data distributions can change over time.

Another line of research has explored the use of large language models (LLMs) for time series forecasting. The Time-LLM \[[9](http://arxiv.org/abs/2310.01728)\] framework reprograms LLMs for general time series forecasting, aligning time series data with natural language through text prototypes. This approach enables zero-shot learning and has shown promising results in both few-shot and zero-shot settings. However, recent studies have questioned the effectiveness of LLMs for time series forecasting, with some findings suggesting that replacing the LLM component with a basic attention layer can yield comparable or even better results \[[18](http://arxiv.org/abs/2406.16964)\]. This highlights the need for more rigorous evaluation of LLMs in this domain.

In addition to these models, the iTransformer \[[7](http://arxiv.org/abs/2310.06625)\] and Autoformer \[[11](http://arxiv.org/abs/2106.13008)\] frameworks have been developed to address specific limitations of Transformers in time series forecasting. The iTransformer introduces an inverted architecture that improves performance on long-term forecasting tasks, while the Autoformer incorporates an Auto-Correlation mechanism to enhance efficiency and accuracy. These models demonstrate the potential of architectural innovations to improve forecasting performance.

Overall, the field of time series forecasting has seen significant advancements, with a growing emphasis on end-to-end frameworks that integrate forecasting and decision-making. The proposed RTS-PnO framework builds on these insights, introducing a risk-aware approach that aligns forecasting and optimization objectives while being agnostic to the underlying forecasting model \[[1](http://arxiv.org/abs/2211.14730)\].

### References

1. \[[1](http://arxiv.org/abs/2211.14730)\] A Time Series is Worth 64 Words: Long-term Forecasting with Transformers  
2. \[[2](http://arxiv.org/abs/1912.09363)\] Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting  
3. \[[3](http://arxiv.org/abs/2205.14415)\] Non-stationary Transformers: Exploring the Stationarity in Time Series Forecasting  
4. \[[4](http://arxiv.org/abs/2205.13504)\] Are Transformers Effective for Time Series Forecasting?  
5. \[[5](http://arxiv.org/abs/2403.07815)\] Chronos: Learning the Language of Time Series  
6. \[[6](http://arxiv.org/abs/2210.02186)\] TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis  
7. \[[7](http://arxiv.org/abs/2310.06625)\] iTransformer: Inverted Transformers Are Effective for Time Series Forecasting  
8. \[[8](http://arxiv.org/abs/1704.04110)\] DeepAR: Probabilistic Forecasting with Autoregressive Recurrent Networks  
9. \[[9](http://arxiv.org/abs/2310.01728)\] Time-LLM: Time Series Forecasting by Reprogramming Large Language Models  
10. \[[10](http://arxiv.org/abs/1809.04206)\] Temporal pattern attention for multivariate time series forecasting  
11. \[[11](http://arxiv.org/abs/2106.13008)\] Autoformer: Decomposition Transformers with Auto-Correlation for Long-Term Series Forecasting  
12. \[[12](http://arxiv.org/abs/2310.10688)\] A decoder-only foundation model for time-series forecasting  
13. \[[13](http://arxiv.org/abs/2310.07820)\] Large Language Models Are Zero-Shot Time Series Forecasters  
14. \[[14](http://arxiv.org/abs/2004.13408)\] Time-series forecasting with deep learning: a survey  
15. \[[15](http://arxiv.org/abs/2402.02592)\] Unified Training of Universal Time Series Forecasting Transformers  
16. \[[16](http://arxiv.org/abs/2310.03589)\] TimeGPT-1  
17. \[[17](http://arxiv.org/abs/1905.12417)\] Deep Factors for Forecasting  
18. \[[18](http://arxiv.org/abs/2406.16964)\] Are Language Models Actually Useful for Time Series Forecasting?  
19. \[[19](http://arxiv.org/abs/2310.04948)\] TEMPO: Prompt-based Generative Pre-trained Transformer for Time Series Forecasting  
20. \[[20](http://arxiv.org/abs/2105.06643)\] Monash Time Series Forecasting Archive  
21. \[[21](http://arxiv.org/abs/2405.00946)\] SparseTSF: Modeling Long-term Time Series Forecasting with 1k Parameters  
22. \[[22](http://arxiv.org/abs/2303.06053)\] TSMixer: An all-MLP Architecture for Time Series Forecasting  
23. \[[23](https://www.semanticscholar.org/paper/0600a8982abb5ce087efd6ded007c19e4bfcad5d)\] Deep Learning for Time Series Forecasting: A Survey
