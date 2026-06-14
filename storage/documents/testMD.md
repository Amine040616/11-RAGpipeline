What is retrieval augmented generation (RAG)?

Retrieval augmented generation, or RAG, is an architecture for optimizing the performance of an [artificial intelligence (AI)](https://www.ibm.com/think/topics/artificial-intelligence) model by connecting it with external knowledge bases. RAG helps [large language models (LLMs)](https://www.ibm.com/think/topics/large-language-models) deliver more relevant responses at a higher quality.

[Generative AI](https://www.ibm.com/think/topics/generative-ai) (gen AI) models are trained on large datasets and refer to this information to generate outputs. However, training datasets are finite and limited to the information the AI developer can access—public domain works, internet articles, social media content and other publicly accessible data.

RAG allows generative AI models to access additional external knowledge bases, such as internal organizational data, scholarly journals and specialized datasets. By integrating relevant information into the generation process, [chatbots](https://www.ibm.com/think/topics/chatbots) and other [natural language processing (NLP)](https://www.ibm.com/think/topics/natural-language-processing) tools can create more accurate domain-specific content without needing further training.

What is Retrieval-Augmented Generation (RAG)? (6:32 min)

What are the benefits of RAG?

RAG empowers organizations to avoid high retraining costs when adapting generative AI models to domain-specific use cases. Enterprises can use RAG to complete gaps in a [machine learning](https://www.ibm.com/think/topics/machine-learning) model’s knowledge base so it can provide better answers.

The primary benefits of RAG include:

- Cost-efficient AI implementation and [AI scaling](https://www.ibm.com/think/topics/ai-scaling)
- Access to current domain-specific data
- Lower risk of [AI hallucinations](https://www.ibm.com/think/topics/ai-hallucinations)
- Increased user trust
- Expanded use cases
- Enhanced developer control and model maintenance
- Greater data security

Cost-efficient AI implementation and AI scaling

When implementing AI, most organizations first select a foundation model: the [deep-learning](https://www.ibm.com/think/topics/deep-learning) models that serve as the basis for the development of more advanced versions. Foundation models typically have generalized knowledge bases populated with publicly available training data, such as internet content available at the time of training.

Retraining a foundation model or [fine-tuning](https://www.ibm.com/think/topics/fine-tuning) it—where a foundation model is further trained on new data in a smaller, domain-specific dataset—is computationally expensive and resource-intensive. The model adjusts some or all of its parameters to adjust its performance to the new specialized data.

With RAG, enterprises can use internal, authoritative data sources and gain similar model performance increases without retraining. Enterprises can scale their implementation of AI applications as needed while mitigating cost and resource requirement increases.

Access to current and domain-specific data

Generative AI models have a _knowledge cutoff,_ the point at which their training data was last updated. As a model ages further past its knowledge cutoff, it loses relevance over time. RAG systems connect models with supplemental external data in real-time and incorporate up-to-date information into generated responses.

Enterprises use RAG to equip models with specific information such as proprietary customer data, authoritative research and other relevant documents.

RAG models can also connect to the internet with [application programming interfaces (APIs)](https://www.ibm.com/think/topics/api) and gain access to real-time social media feeds and consumer reviews for a better understanding of market sentiment. Meanwhile, access to breaking news and search engines can lead to more accurate responses as models incorporate the retrieved information into the text-generation process.

Lower risk of AI hallucinations

Generative AI models such as OpenAI’s [GPT](https://www.ibm.com/think/topics/gpt#:~:text=GPT%20models%20work%20by%20analyzing,based%20on%20all%20previous%20words.) work by detecting patterns in their data, then using those patterns to predict the most likely outcomes to user inputs. Sometimes models detect patterns that don’t exist. A hallucination or confabulation happens when models present incorrect or made-up information as though it is factual.

RAG anchors LLMs in specific knowledge backed by factual, authoritative and current data. Compared to a generative model operating only on its training data, RAG models tend to provide more accurate answers within the contexts of their external data. While RAG can reduce the risk of hallucinations, it cannot make a model error-proof.

Increased user trust

[Chatbots](https://www.ibm.com/think/topics/chatbots), a common generative AI implementation, answer questions posed by human users. For a chatbot such as ChatGPT to be successful, users need to view its output as trustworthy. RAG models can include citations to the knowledge sources in their external data as part of their responses.

When RAG models cite their sources, human users can verify those outputs to confirm accuracy while consulting the cited works for follow-up clarification and additional information. Corporate data storage is often a complex and siloed maze. RAG responses with citations point users directly toward the materials they need.

Expanded use cases

Access to more data means that one model can handle a wider range of prompts. Enterprises can optimize models and gain more value from them by broadening their knowledge bases, in turn expanding the contexts in which those models generate reliable results.

By combining generative AI with retrieval systems, RAG models can retrieve and integrate information from multiple data sources in response to complex queries.

Enhanced developer control and model maintenance

Modern organizations constantly process massive quantities of data, from order inputs to market projections to employee turnover and more. Effective [data pipeline](https://www.ibm.com/think/topics/data-pipeline) construction and data storage is paramount for strong RAG implementation.

At the same time, developers and [data scientists](https://www.ibm.com/think/topics/data-science) can tweak the data sources to which models have access at any time. Repositioning a model from one task to another becomes a task of adjusting its external knowledge sources as opposed to fine-tuning or retraining. If fine-tuning is needed, developers can prioritize that work instead of managing the model’s data sources.

Greater data security

Because RAG connects a model to external knowledge sources rather than incorporating that knowledge into the model’s training data, it maintains a divide between the model and that external knowledge. Enterprises can use RAG to preserve first-party data while simultaneously granting models access to it—access that can be revoked at any time.

However, enterprises must be vigilant to maintain the security of the external databases themselves. RAG uses [vector databases](https://www.ibm.com/think/topics/vector-database), which use [embeddings](https://www.ibm.com/think/topics/embedding) to convert data points to numerical representations. If these databases are breached, attackers can reverse the [vector embedding](https://www.ibm.com/think/topics/vector-embedding) process and access the original data, especially if the vector database is unencrypted.