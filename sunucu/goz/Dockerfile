# AE Göz · Görüntü İşleme (CPU). Lisanslar: OWLv2/RT-DETR/CLIPSeg Apache-2.0, supervision MIT, transformers Apache-2.0.
# Sunucu işlemcisi x86-64-v2 desteklemiyor: NumPy 1.26'ya sabit (foto_onarim ile aynı ayar).
FROM python:3.11-slim
ENV PIP_NO_CACHE_DIR=1 PYTHONUNBUFFERED=1
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends ffmpeg fonts-dejavu-core libgl1 libglib2.0-0 curl && rm -rf /var/lib/apt/lists/*
RUN pip install -q torch==2.3.1 torchvision==0.18.1 --index-url https://download.pytorch.org/whl/cpu
RUN pip install -q "numpy==1.26.4" opencv-python-headless==4.10.0.84 transformers==4.46.3 "huggingface_hub==0.26.5" \
      scipy==1.13.1 matplotlib==3.8.4 defusedxml pyyaml pillow==10.4.0 \
      fastapi==0.115.6 uvicorn==0.32.1 python-multipart==0.0.20 && \
    pip install -q --no-deps supervision==0.25.1 && \
    pip install -q --force-reinstall --no-deps numpy==1.26.4 && \
    python -c "import numpy, cv2, torch, transformers, supervision, scipy; print('kutuphaneler', numpy.__version__, torch.__version__, transformers.__version__, supervision.__version__)"
COPY indir.py /tmp/indir.py
RUN python /tmp/indir.py /modeller && rm /tmp/indir.py
# Canlı analiz (tarayıcıda çalışır): MediaPipe tasks-vision 1.5.0 + EfficientDet-Lite modelleri (Apache-2.0), kendi sunucumuzdan verilir
RUN mkdir -p /app/canli_lib && cd /tmp && \
    curl -sfL -o tv.tgz https://registry.npmjs.org/@mediapipe/tasks-vision/-/tasks-vision-1.5.0.tgz && tar xzf tv.tgz && \
    grep -q '"license": "Apache-2.0"' package/package.json && \
    cp package/vision_bundle.mjs package/wasm/vision_wasm_internal.js package/wasm/vision_wasm_internal.wasm \
       package/wasm/vision_wasm_module_internal.js package/wasm/vision_wasm_module_internal.wasm /app/canli_lib/ && \
    rm -rf package tv.tgz && \
    M=https://storage.googleapis.com/mediapipe-models/object_detector && \
    for n in 0 2; do curl -sfL -o /app/canli_lib/lite$n.tflite $M/efficientdet_lite$n/float16/1/efficientdet_lite$n.tflite \
      || curl -sfL -o /app/canli_lib/lite$n.tflite $M/efficientdet_lite$n/int8/1/efficientdet_lite$n.tflite; done && \
    ls -la /app/canli_lib && test $(stat -c %s /app/canli_lib/lite0.tflite) -gt 1000000 && test $(stat -c %s /app/canli_lib/lite2.tflite) -gt 1000000
ENV HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 GOZ_MODEL=/modeller GOZ_VERI=/veri MPLCONFIGDIR=/tmp/mpl
RUN useradd -u 1600 -m goz && mkdir -p /veri && chown goz /veri
WORKDIR /app
COPY sozluk.py motor.py app.py arayuz.html canli.html deneme.py /app/
USER goz
EXPOSE 8300
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8300", "--workers", "1", "--timeout-keep-alive", "30", "--no-server-header"]
