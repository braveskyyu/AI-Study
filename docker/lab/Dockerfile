# Python lab image for the AI examples: classic ML (scikit-learn), deep learning (PyTorch, CPU only)
# and the OpenAI-compatible client used to talk to Ollama.
FROM python:3.12-slim

WORKDIR /labs

COPY requirements.txt /tmp/requirements.txt

# CPU-only PyTorch wheel (~200 MB instead of ~2 GB for the CUDA build)
RUN pip install --no-cache-dir torch==2.5.1 --index-url https://download.pytorch.org/whl/cpu \
 && pip install --no-cache-dir -r /tmp/requirements.txt

CMD ["python"]
