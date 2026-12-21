# TripoSR (MIT, VAST-AI-Research/TripoSR): tek görselden 3D model, CPU, tampon bölge.
# Ağırlıklar imaja gömülür; kapsayıcı ağsız (--network none) çalışır. Sunucu işlemcisi x86-64-v2 desteklemez: NumPy 1.26.
FROM python:3.11-slim
ENV PIP_NO_CACHE_DIR=1 PYTHONUNBUFFERED=1 HF_HOME=/hf HF_HUB_DISABLE_TELEMETRY=1
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends curl && rm -rf /var/lib/apt/lists/*
RUN pip install -q torch==2.3.1 --index-url https://download.pytorch.org/whl/cpu
RUN pip install -q "numpy==1.26.4" "scipy==1.11.4" "scikit-image==0.22.0" "Pillow==10.4.0" omegaconf==2.3.0 einops==0.7.0 \
    transformers==4.35.0 "huggingface-hub==0.17.3" trimesh==4.0.5 "imageio==2.34.2"
RUN mkdir -p /app && curl -sfL https://github.com/VAST-AI-Research/TripoSR/archive/107cefdc244c39106fa830359024f6a2f1c78871.tar.gz | tar xz -C /app --strip-components=1
# derleme isteyen torchmcubes yerine aynı işi yapan ince katman; arka plan silme (rembg) bu denemede kullanılmaz
COPY torchmcubes.py rembg.py uret.py /app/
WORKDIR /app
RUN python uret.py --indir
ENV HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
ENTRYPOINT ["python", "/app/uret.py"]
