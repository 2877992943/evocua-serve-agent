

python -m sglang.launch_server \
   --enable-multimodal \
   --model-path /data/share_d4/models/hub/MEITUAN/EvoCUA-8B-20260105 \
   --host 0.0.0.0 \
   --port 22009 \
   --disable-radix-cache \
   --attention-backend flashinfer \
   --mm-attention-backend fa3 \
   --mem-fraction-static 0.8 \
   --log-level info \
   --tp 1

