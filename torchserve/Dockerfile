# syntax = docker/dockerfile:1.2

FROM continuumio/miniconda3:24.1.2-0

# 1. 安裝系統依賴 (保持合併以節省空間)
RUN mkdir -p /usr/share/man/man1 && \
    apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install --no-install-recommends -y \
    ca-certificates curl vim sudo default-jre git gcc build-essential wget && \
    rm -rf /var/lib/apt/lists/*

RUN conda install python=3.8.13 -y

# 2. 核心：合併所有 Python 安裝並立即清除快取 (這是防止爆空間的關鍵)
RUN pip install --no-cache-dir openmim torchserve torch==2.0.0 torchvision==0.15.1 'scipy<1.8.0' 'numpy==1.23.5' && \
    mim install --no-cache-dir mmcv-full==1.7.0 && \
    pip install --no-cache-dir mmdet==2.27.0 && \
    git clone https://github.com/jin-s13/xtcocoapi.git /tmp/xtcocoapi && \
    cd /tmp/xtcocoapi && pip install -r requirements.txt && python setup.py install && \
    pip install --no-cache-dir mmpose==0.29.0 && \
    rm -rf /root/.cache/pip /root/.cache/mim /tmp/xtcocoapi

# 3. 準備 torchserve 模型 (模型檔很大，分開寫)
RUN mkdir -p /home/torchserve/model-store && \
    wget -q https://github.com/facebookresearch/AnimatedDrawings/releases/download/v0.0.1/drawn_humanoid_detector.mar -P /home/torchserve/model-store/ && \
    wget -q https://github.com/facebookresearch/AnimatedDrawings/releases/download/v0.0.1/drawn_humanoid_pose_estimator.mar -P /home/torchserve/model-store/

COPY config.properties /home/torchserve/config.properties

# 啟動指令
CMD /opt/conda/bin/torchserve --start --disable-token-auth --ts-config /home/torchserve/config.properties && sleep infinity