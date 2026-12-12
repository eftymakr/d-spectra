## Related Works

De novo genome assembly has been a focal point of computational biology for decades, with significant advancements in both algorithmic approaches and hardware acceleration. Early methods relied on de Bruijn graphs to model overlapping k-mers, but these approaches faced limitations in terms of memory usage and computational efficiency \[[7](http://arxiv.org/abs/1106.2603)\]. The exponential growth of genomic data has necessitated scalable, high-performance solutions, particularly for large and complex genomes \[[3](http://arxiv.org/abs/2207.04350)\]. 

Several studies have explored distributed-memory parallelism to address the computational demands of de novo assembly. For instance, the HipMer assembler was designed for extreme-scale analysis, leveraging efficient parallelization of the Meraculous code to handle large supercomputers with tens of thousands of cores \[[3](http://arxiv.org/abs/2207.04350)\]. Similarly, the PPA-assembler toolkit adopted a de Bruijn graph-based approach and ran on Google's Pregel framework, demonstrating superior performance compared to existing assemblers \[[2](http://arxiv.org/abs/1801.04453)\]. These approaches highlight the importance of parallelism in managing the computational complexity of genome assembly.

Recent work has also focused on reducing memory footprints and improving scalability. SparseAssembler introduced a sparse de Bruijn graph structure, significantly lowering memory requirements while maintaining comparable assembly quality \[[7](http://arxiv.org/abs/1106.2603)\]. This was further refined in SparseAssembler2, which used a sparse k-mer graph to achieve similar memory efficiency and improved robustness \[[8](http://arxiv.org/abs/1108.3556)\]. These innovations are crucial for handling the large-scale genomic data now being generated.

In addition to algorithmic improvements, hardware-software co-design has emerged as a promising avenue for accelerating genome assembly. The diBELLA 2D pipeline demonstrated near-linear scaling with over 80% parallel efficiency for the human genome, reducing runtime for overlap detection by 1.2–1.3× compared to state-of-the-art methods \[[5](http://arxiv.org/abs/2010.10055)\]. Similarly, the ntLink tool leveraged long-read sequencing data to improve scaffolding and mapping, offering a resource-efficient approach for genome assembly \[[6](http://arxiv.org/abs/2301.08785)\]. These tools reflect the ongoing efforts to enhance both the accuracy and efficiency of de novo assembly.

Quantum computing has also been explored as a potential solution for genome assembly, with quantum and quantum-inspired optimization techniques showing promise in solving complex computational problems \[[9](http://arxiv.org/abs/2004.06719)\]. However, these approaches are still in early stages and have not yet been widely adopted in mainstream bioinformatics pipelines.

Finally, the use of GPU schedulers has been proposed to improve performance in distributed-memory parallel genome assembly. For example, three GPU schedulers were developed to accommodate multiple MPI processes and GPUs, with one-to-one scheduling achieving a 7–8× speed-up using 25 MPI processes compared to the baseline \[[11](http://arxiv.org/abs/2309.07270)\]. These developments underscore the growing interest in leveraging hardware acceleration to overcome the computational bottlenecks in de novo assembly.

### References

1. \[[3](http://arxiv.org/abs/2207.04350)\] Document 1: "Extreme-Scale De Novo Genome Assembly"  
2. \[[2](http://arxiv.org/abs/1801.04453)\] Document 2: "Scalable De Novo Genome Assembly Using Pregel"  
3. \[[7](http://arxiv.org/abs/1106.2603)\] Document 7: "SparseAssembler: de novo Assembly with the Sparse de Bruijn Graph"  
4. \[[8](http://arxiv.org/abs/1108.3556)\] Document 8: "SparseAssembler2: Sparse k-mer Graph for Memory Efficient Genome Assembly"  
5. \[[5](http://arxiv.org/abs/2010.10055)\] Document 5: "Parallel String Graph Construction and Transitive Reduction for De Novo Genome Assembly"  
6. \[[6](http://arxiv.org/abs/2301.08785)\] Document 6: "ntLink: A Toolkit for De Novo Genome Assembly Scaffolding and Mapping Using Long Reads"  
7. \[[9](http://arxiv.org/abs/2004.06719)\] Document 9: "Genome assembly using quantum and quantum-inspired annealing"  
8. \[[11](http://arxiv.org/abs/2309.07270)\] Document 11: "GPU Scheduler for De Novo Genome Assembly with Multiple MPI Processes"
