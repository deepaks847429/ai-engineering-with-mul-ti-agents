# Phase 46 — Transformers from Scratch (bootcamp Module 30)

> Deep Learning track. Topics copied from the [ML & DL roadmap](../ML-DL-ROADMAP.md). Notes, exercises and solutions get added here when you reach this phase.

### Module 46 — Transformers from Scratch (bootcamp Module 30)

> Notes already started in [Transformers/](../Transformers/README.md): vectors, attention, feed-forward network, one transformer block.

- [ ] Why Transformers replaced RNNs
- [ ] Self-attention: query, key, value; scaled dot-product attention
- [ ] Multi-head attention
- [ ] Positional encoding: sinusoidal, learned, relative, RoPE
- [ ] Masked (causal) attention; cross-attention
- [ ] Residual connections and Layer Norm; pre-norm vs post-norm
- [ ] Feed-forward network inside a block
- [ ] The full Transformer architecture
- [ ] Encoder-only (BERT), decoder-only (GPT), encoder-decoder (T5, BART)
- [ ] Pretraining objectives: MLM, CLM, next-sentence prediction, span corruption; GPT vs BERT
- [ ] Tokenizers: BPE, WordPiece, SentencePiece, Unigram
- [ ] Building a custom BPE tokenizer
- [ ] Decoding strategies: greedy, beam, top-k, top-p, temperature
- [ ] Attention cost: O(n²) and why context length is expensive
- [ ] Hugging Face `transformers` under the hood
- 🛠 **Project:** build and train a mini GPT (character or BPE level) from scratch in PyTorch
