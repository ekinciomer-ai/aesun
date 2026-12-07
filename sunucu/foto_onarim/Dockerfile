# Foto Onarım motoru (tampon): Real-ESRGAN (BSD-3) + GFPGAN (Apache-2.0), CPU.
# Ağırlıklar imaja gömülür; kapsayıcı ağsız (--network none) çalışır.
FROM python:3.11-slim
ENV PIP_NO_CACHE_DIR=1 PYTHONUNBUFFERED=1
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends libgl1 libglib2.0-0 curl && rm -rf /var/lib/apt/lists/*
RUN pip install -q torch==2.3.1 torchvision==0.18.1 --index-url https://download.pytorch.org/whl/cpu
RUN pip install -q "numpy<2" opencv-python-headless==4.10.0.84 && \
    pip install -q --no-build-isolation basicsr==1.4.2 facexlib==0.3.0 gfpgan==1.3.8 realesrgan==0.3.0
# basicsr eski torchvision yolunu arıyor; yeni yola çevir
RUN f=$(python -c "import site;print(site.getsitepackages()[0])")/basicsr/data/degradations.py && \
    sed -i 's/torchvision.transforms.functional_tensor/torchvision.transforms.functional/' "$f"
# sunucu işlemcisi x86-64-v2 desteklemiyor: NumPy 2 çalışmaz, 1.26'ya sabitle ve kurulumda dene
RUN pip install -q --force-reinstall --no-deps "numpy==1.26.4" && \
    python -c "import numpy, cv2, torch, gfpgan, realesrgan; print('kutuphaneler tamam', numpy.__version__, torch.__version__)"
WORKDIR /app
RUN mkdir -p gfpgan/weights agirlik && \
    curl -sfL -o agirlik/GFPGANv1.4.pth https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth && \
    curl -sfL -o agirlik/RealESRGAN_x4plus.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth && \
    curl -sfL -o agirlik/realesr-general-x4v3.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth && \
    curl -sfL -o agirlik/realesr-general-wdn-x4v3.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-wdn-x4v3.pth && \
    curl -sfL -o gfpgan/weights/detection_Resnet50_Final.pth https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_Resnet50_Final.pth && \
    curl -sfL -o gfpgan/weights/parsing_parsenet.pth https://github.com/xinntao/facexlib/releases/download/v0.2.2/parsing_parsenet.pth && \
    ls -la agirlik gfpgan/weights
COPY onar.py /app/onar.py
ENTRYPOINT ["python", "/app/onar.py"]
