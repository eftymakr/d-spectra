## Related Works

Federated unlearning has emerged as a critical research area in the context of privacy-preserving machine learning, particularly in response to the "right to be forgotten" (RTBF) legislation \[[1](http://arxiv.org/abs/2203.07320)\]. This concept allows users to request the removal of their data from a trained model, a necessity in distributed learning frameworks like Federated Learning (FL) \[[2](http://arxiv.org/abs/2310.20448)\]. Early works focused on centralized unlearning, where full access to training data is available for the server to perform unlearning \[[3](https://www.semanticscholar.org/paper/eadeffdec9fac8fd7f9aea732ca410eb082b7dcf)\]. However, FL introduces unique challenges, as data remains local to clients, and the server cannot access all training data \[[4](http://arxiv.org/abs/2207.05521)\]. This necessitates the development of novel unlearning strategies tailored to FL's distributed nature \[[5](http://arxiv.org/abs/2205.12709)\].

Several approaches have been proposed to address federated unlearning. One notable method is FedEraser, which leverages historical parameter updates stored at the server to reconstruct an unlearned model without retraining from scratch \[[6](https://www.semanticscholar.org/paper/06edb1f6eadb6c141d720fcca4c854578dc5d670)\]. This approach significantly reduces the time required for unlearning while maintaining model utility \[[7](https://www.semanticscholar.org/paper/39da2d48f2132b919405e3bb6df6ece44ac6e15a)\]. Similarly, the paper \[[8](http://arxiv.org/abs/2210.10958)\] introduces a method that first performs local unlearning at the client and then uses the locally unlearned model as initialization for a few rounds of federated learning, achieving performance comparable to retraining from scratch \[[9](https://www.semanticscholar.org/paper/a52c3ec7325e81bd87fdf8d74bf9acfd1e1ffe5f)\].

Another line of research focuses on verifiable federated unlearning, ensuring that the unlearning effect can be independently verified \[[10](http://arxiv.org/abs/2209.02299)\]. The VeriFi framework introduces mechanisms for marking and checking the unlearning effect, allowing clients to verify that their data has been effectively removed from the global model \[[11](http://arxiv.org/abs/2401.11018)\]. This is crucial for ensuring compliance with privacy regulations and maintaining user trust \[[12](http://arxiv.org/abs/2401.05146)\].

Efforts have also been made to improve the efficiency and accuracy of federated unlearning. For instance, the paper \[[13](https://www.semanticscholar.org/paper/efab3b30d6f67f55c68f9dc7c65b2b54b1789030)\] proposes a method that uses momentum degradation to erase implicit knowledge from the model, ensuring smooth transitions to the retrained model's state \[[14](https://www.semanticscholar.org/paper/eff2be3b3ccfb1fc0650432b9b611ebd11ba0feb)\]. Additionally, the Exact-Fun approach introduces a quantized federated learning algorithm to enable exact and efficient unlearning, achieving high performance with minimal degradation \[[15](https://www.semanticscholar.org/paper/a5f39bcd6198b26997b77233ff81a14e6bc8a32d)\].

In the context of recommendation systems, federated unlearning has been explored to address the "right to be forgotten" while maintaining model performance \[[16](http://arxiv.org/abs/2201.09441)\]. The FRU method, inspired by transaction rollback mechanisms, enables efficient unlearning by rolling back and calibrating historical parameter updates \[[17](http://arxiv.org/abs/2302.12448)\]. This approach is particularly relevant in scenarios where clients may withdraw their data or contribute malicious updates \[[18](https://www.semanticscholar.org/paper/2f69d7e9a7428a7e31de83b993a2142d0c2cde67)\].

Recent studies have also focused on the challenges of unlearning in the presence of malicious clients and data poisoning attacks \[[19](https://www.semanticscholar.org/paper/a08f1c5c9f0bdb24f0dc75c0d969eb353899156b)\]. Techniques such as differential privacy and secure aggregation have been employed to ensure the privacy and integrity of the unlearning process \[[20](http://arxiv.org/abs/2110.11794)\]. Furthermore, the paper \[[21](https://www.semanticscholar.org/paper/70954dd11d1463bc665f803d84b15a4d83805ec0)\] introduces a method for removing backdoors from federated models, leveraging machine unlearning to eliminate adversarial influences \[[22](http://arxiv.org/abs/2304.10638)\].

Overall, the field of federated unlearning has seen significant advancements, with various methods proposed to address the challenges of data removal in distributed learning systems. These approaches aim to balance privacy, efficiency, and model performance, ensuring compliance with regulatory requirements and user expectations \[[23](https://www.semanticscholar.org/paper/4e26fc4fe687c7471e44f2a5e6feef0facfc4be1)\].

References:

1. \[[1](http://arxiv.org/abs/2203.07320)\] http://arxiv.org/abs/2203.07320  
2. \[[2](http://arxiv.org/abs/2310.20448)\] http://arxiv.org/abs/2310.20448  
3. \[[3](https://www.semanticscholar.org/paper/eadeffdec9fac8fd7f9aea732ca410eb082b7dcf)\] http://arxiv.org/abs/2207.05521  
4. \[[4](http://arxiv.org/abs/2207.05521)\] http://arxiv.org/abs/2205.12709  
5. \[[5](http://arxiv.org/abs/2205.12709)\] http://arxiv.org/abs/2210.10958  
6. \[[6](https://www.semanticscholar.org/paper/06edb1f6eadb6c141d720fcca4c854578dc5d670)\] https://www.semanticscholar.org/paper/eadeffdec9fac8fd7f9aea732ca410eb082b7dcf  
7. \[[7](https://www.semanticscholar.org/paper/39da2d48f2132b919405e3bb6df6ece44ac6e15a)\] http://arxiv.org/abs/2207.05521  
8. \[[8](http://arxiv.org/abs/2210.10958)\] http://arxiv.org/abs/2207.05521  
9. \[[9](https://www.semanticscholar.org/paper/a52c3ec7325e81bd87fdf8d74bf9acfd1e1ffe5f)\] http://arxiv.org/abs/2207.05521  
10. \[[10](http://arxiv.org/abs/2209.02299)\] http://arxiv.org/abs/2205.12709  
11. \[[11](http://arxiv.org/abs/2401.11018)\] http://arxiv.org/abs/2205.12709  
12. \[[12](http://arxiv.org/abs/2401.05146)\] http://arxiv.org/abs/2210.10958  
13. \[[13](https://www.semanticscholar.org/paper/efab3b30d6f67f55c68f9dc7c65b2b54b1789030)\] http://arxiv.org/abs/2207.05521  
14. \[[14](https://www.semanticscholar.org/paper/eff2be3b3ccfb1fc0650432b9b611ebd11ba0feb)\] http://arxiv.org/abs/2207.05521  
15. \[[15](https://www.semanticscholar.org/paper/a5f39bcd6198b26997b77233ff81a14e6bc8a32d)\] https://www.semanticscholar.org/paper/a5f39bcd6198b26997b77233ff81a14e6bc8a32d  
16. \[[16](http://arxiv.org/abs/2201.09441)\] http://arxiv.org/abs/2201.09441  
17. \[[17](http://arxiv.org/abs/2302.12448)\] http://arxiv.org/abs/2210.10958  
18. \[[18](https://www.semanticscholar.org/paper/2f69d7e9a7428a7e31de83b993a2142d0c2cde67)\] https://www.semanticscholar.org/paper/2f69d7e9a7428a7e31de83b993a2142d0c2cde67  
19. \[[19](https://www.semanticscholar.org/paper/a08f1c5c9f0bdb24f0dc75c0d969eb353899156b)\] http://arxiv.org/abs/2110.11794  
20. \[[20](http://arxiv.org/abs/2110.11794)\] http://arxiv.org/abs/2302.12448  
21. \[[21](https://www.semanticscholar.org/paper/70954dd11d1463bc665f803d84b15a4d83805ec0)\] https://www.semanticscholar.org/paper/70954dd11d1463bc665f803d84b15a4d83805ec0  
22. \[[22](http://arxiv.org/abs/2304.10638)\] http://arxiv.org/abs/2304.10638  
23. \[[23](https://www.semanticscholar.org/paper/4e26fc4fe687c7471e44f2a5e6feef0facfc4be1)\] https://www.semanticscholar.org/paper/4e26fc4fe687c7471e44f2a5e6feef0facfc4be1
