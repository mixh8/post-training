# 🔗 Additional References & Resources

Comprehensive list of tools, libraries, datasets, and resources for post-training.

---

## 🛠️ Libraries & Tools

### Core Training Libraries
- **[Transformers](https://github.com/huggingface/transformers)** - HuggingFace's main library
- **[TRL](https://github.com/huggingface/trl)** - Transformer Reinforcement Learning
- **[PEFT](https://github.com/huggingface/peft)** - Parameter-Efficient Fine-Tuning
- **[Accelerate](https://github.com/huggingface/accelerate)** - PyTorch training utilities
- **[DeepSpeed](https://github.com/microsoft/DeepSpeed)** - Distributed training optimization

### Distributed Training
- **[FSDP](https://pytorch.org/docs/stable/fsdp.html)** - PyTorch Fully Sharded Data Parallel
- **[Megatron-LM](https://github.com/NVIDIA/Megatron-LM)** - NVIDIA's distributed training
- **[Horovod](https://github.com/horovod/horovod)** - Distributed deep learning

### Evaluation & Benchmarking
- **[lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)** - EleutherAI eval
- **[HELM](https://crfm.stanford.edu/helm/)** - Stanford's holistic evaluation
- **[OpenAI Evals](https://github.com/openai/evals)** - Evaluation framework
- **[AlpacaEval](https://github.com/tatsu-lab/alpaca_eval)** - Instruction-following eval

### Inference & Deployment
- **[vLLM](https://github.com/vllm-project/vllm)** - Fast inference engine
- **[Text Generation Inference](https://github.com/huggingface/text-generation-inference)** - HF serving
- **[llama.cpp](https://github.com/ggerganov/llama.cpp)** - Efficient CPU inference
- **[Ollama](https://ollama.ai/)** - Local model serving

---

## 📊 Datasets

### Instruction-Following
- **[Alpaca](https://github.com/tatsu-lab/stanford_alpaca)** - 52K instruction-following
- **[Dolly](https://huggingface.co/datasets/databricks/databricks-dolly-15k)** - 15K instructions
- **[FLAN](https://github.com/google-research/FLAN)** - Instruction fine-tuning collection
- **[ShareGPT](https://huggingface.co/datasets/anon8231489123/ShareGPT_Vicuna_unfiltered)** - Real conversations

### Preference Data (for RLHF/DPO)
- **[Anthropic HH-RLHF](https://huggingface.co/datasets/Anthropic/hh-rlhf)** - Helpful & harmless
- **[OpenAssistant](https://huggingface.co/datasets/OpenAssistant/oasst1)** - Multilingual preferences
- **[UltraFeedback](https://huggingface.co/datasets/openbmb/UltraFeedback)** - 64K preferences
- **[Stack Exchange Preferences](https://huggingface.co/datasets/lvwerra/stack-exchange-paired)** - Technical Q&A

### Safety & Alignment
- **[TruthfulQA](https://github.com/sylinrl/TruthfulQA)** - Testing truthfulness
- **[RealToxicityPrompts](https://toxicdegeneration.allenai.org/)** - Toxicity testing
- **[CValues](https://github.com/X-PLUG/CValues)** - Safety alignment dataset

### General Purpose
- **[RedPajama](https://github.com/togethercomputer/RedPajama-Data)** - Open training data
- **[The Stack](https://huggingface.co/datasets/bigcode/the-stack)** - Code datasets
- **[C4](https://huggingface.co/datasets/c4)** - Colossal Clean Crawled Corpus

---

## 📝 Key Papers by Topic

### RLHF Foundations
```
- InstructGPT (2022) - arxiv:2203.02155
- Anthropic HHH (2022) - arxiv:2204.05862
- LLaMA 2 (2023) - arxiv:2307.09288
- Sparrow (2022) - arxiv:2209.14375
```

### Preference Optimization
```
- DPO (2023) - arxiv:2305.18290
- IPO (2023) - arxiv:2310.12036
- KTO (2024) - arxiv:2402.01306
- ORPO (2024) - arxiv:2403.07691
```

### PEFT Methods
```
- LoRA (2021) - arxiv:2106.09685
- QLoRA (2023) - arxiv:2305.14314
- Prefix-Tuning (2021) - arxiv:2101.00190
- DoRA (2024) - arxiv:2402.09353
```

### Evaluation & Safety
```
- HELM (2022) - arxiv:2211.09110
- Red Teaming (2022) - arxiv:2202.03286
- TruthfulQA (2021) - arxiv:2109.07958
- Constitutional AI (2022) - arxiv:2212.08073
```

---

## 🎓 Courses & Tutorials

### University Courses
- **Stanford CS224N**: Natural Language Processing with Deep Learning
- **Stanford CS324**: Large Language Models
- **Stanford CS25**: Transformers United
- **Berkeley CS294-158**: Deep Unsupervised Learning

### Online Courses
- **Fast.ai**: Practical Deep Learning for Coders
- **HuggingFace Course**: NLP with Transformers
- **DeepLearning.AI**: ChatGPT Prompt Engineering
- **Spinning Up in Deep RL**: OpenAI's RL course

### Tutorials & Guides
- [HuggingFace PEFT Guide](https://huggingface.co/docs/peft)
- [TRL Documentation](https://huggingface.co/docs/trl)
- [Maxime Labonne's LLM Course](https://github.com/mlabonne/llm-course)
- [Sebastian Raschka's LLM Workshop](https://github.com/rasbt/LLM-workshop-2024)

---

## 🏢 Research Organizations

### Industry Labs
- **OpenAI** - GPT models, InstructGPT, RLHF
- **Anthropic** - Claude, Constitutional AI, safety research
- **Google DeepMind** - Gemini, Sparrow, alignment research
- **Meta AI** - LLaMA, research infrastructure
- **Microsoft Research** - Orca, Phi models

### Academic Groups
- **Stanford CRFM** - Center for Research on Foundation Models
- **Berkeley BAIR** - AI research lab
- **Princeton NLP** - Natural language processing
- **CMU NLP** - Language technologies
- **NYU CILVR** - Computational intelligence and learning

### Open Source Communities
- **EleutherAI** - Open source LLMs
- **HuggingFace** - Model hub and tools
- **Together AI** - Collaborative AI research
- **LAION** - Large-scale AI datasets

---

## 💻 Computing Resources

### Free/Educational
- **[Google Colab](https://colab.research.google.com/)** - Free GPU notebooks
- **[Kaggle Notebooks](https://www.kaggle.com/code)** - Free GPU time
- **[Lightning AI](https://lightning.ai/)** - Cloud development
- **[HuggingFace Spaces](https://huggingface.co/spaces)** - Free inference

### Cloud Providers
- **[Lambda Labs](https://lambdalabs.com/)** - GPU cloud
- **[RunPod](https://www.runpod.io/)** - Affordable GPU rental
- **[Vast.ai](https://vast.ai/)** - Decentralized GPU marketplace
- **AWS, GCP, Azure** - Major cloud providers

### Model Hosting
- **[HuggingFace Model Hub](https://huggingface.co/models)** - Free model hosting
- **[Replicate](https://replicate.com/)** - API for models
- **[Modal](https://modal.com/)** - Serverless GPU

---

## 📱 Communities & Forums

### Discussion Forums
- **[HuggingFace Forums](https://discuss.huggingface.co/)**
- **[EleutherAI Discord](https://discord.gg/eleutherai)**
- **[r/MachineLearning](https://reddit.com/r/MachineLearning)**
- **[r/LocalLLaMA](https://reddit.com/r/LocalLLaMA)**

### Social Media
- **Twitter/X**: Follow researchers and labs
- **LinkedIn**: Professional networking
- **YouTube**: Lecture recordings and tutorials

### Newsletters
- **The Batch** (DeepLearning.AI)
- **Import AI** (Jack Clark)
- **TLDR AI**
- **The Sequence** (Jesus Rodriguez)

---

## 🔬 Research Tools

### Experiment Tracking
- **[Weights & Biases](https://wandb.ai/)** - Experiment tracking
- **[TensorBoard](https://www.tensorflow.org/tensorboard)** - Visualization
- **[MLflow](https://mlflow.org/)** - ML lifecycle management

### Data Annotation
- **[Label Studio](https://labelstud.io/)** - Data labeling
- **[Prodigy](https://prodi.gy/)** - Annotation tool
- **[Argilla](https://argilla.io/)** - Feedback collection

### Code & Documentation
- **[GitHub Copilot](https://github.com/features/copilot)** - AI coding assistant
- **[Cursor](https://cursor.sh/)** - AI code editor
- **[Notion](https://notion.so/)** - Documentation

---

## 📖 Recommended Reading Order

1. **Week 1**: InstructGPT paper + HF Documentation
2. **Week 2**: RLHF papers (Anthropic HHH, Learning to Summarize)
3. **Week 3**: DPO and preference optimization papers
4. **Week 4**: LoRA, QLoRA, and PEFT methods
5. **Week 5**: Evaluation and safety papers
6. **Week 6**: LLaMA 2 paper for end-to-end understanding

---

## 🎯 Next Steps After This Course

1. **Build Projects**: Create your own fine-tuned models
2. **Contribute**: Open source contributions to HF, TRL, etc.
3. **Research**: Read latest papers on arXiv
4. **Community**: Join Discord/forums, share learnings
5. **Advanced Topics**: Multi-modal models, agents, tool use
6. **Production**: Learn deployment, monitoring, scaling

---

## 📚 Curated Paper Lists

- [Awesome RLHF](https://github.com/opendilab/awesome-RLHF)
- [Awesome LLM](https://github.com/Hannibal046/Awesome-LLM)
- [Awesome Instruction Learning](https://github.com/RenzeLou/awesome-instruction-learning)

---

**Keep Learning!** The field moves fast - follow researchers on Twitter, read arXiv daily, and experiment constantly.

